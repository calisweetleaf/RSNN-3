#!/usr/bin/env python3
"""JSON-lines stdio bridge for the RSNN-3 / Rosemary TypeScript TUI.

Loads the unified native C++ ``model.lqt`` + full continuous-learning runtime
(``ChatSession`` -> ``RosemaryFullLoop`` -> ``CognitiveEngine`` -> ``rcf_core`` ->
``SECT``/``URSMIF`` -> ``BVT-2`` -> ``IALA`` -> ``RSL`` -> ``LQT``/``RWA`` ->
``RecursiveTextGenerator`` -> ``SovereigntyCore`` -> ``AutonomousModelAssimilator``),
and runs the live browser telemetry server on ``--viz-port`` in a background thread.

Stdout is strictly newline-delimited JSON events; all Python logging is routed to
``<model_dir>/chat/chat.log``.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import logging
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def _emit(proto_out, obj: Dict[str, Any]) -> None:
    proto_out.write(json.dumps(obj, default=str) + "\n")
    proto_out.flush()


def _start_viz_thread(model_path: Path, host: str, port: int) -> Optional[ThreadingHTTPServer]:
    from runtime.viz.live_server import HTML_PAGE, collect_state

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *a: Any) -> None:
            return

        def do_GET(self) -> None:
            if self.path.startswith("/api/state"):
                body = json.dumps(collect_state(model_path), default=str).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                body = HTML_PAGE.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

    try:
        server = ThreadingHTTPServer((host, port), Handler)
    except OSError:
        return None
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    return server


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="RSNN-3 / Rosemary JSON-lines TUI runtime bridge")
    ap.add_argument("--model", type=Path, default=REPO_ROOT / "runtime/runs/rosemary_live_v3/model.lqt")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--save-every", type=int, default=3)
    ap.add_argument("--viz-host", default="127.0.0.1")
    ap.add_argument("--viz-port", type=int, default=8788)
    ap.add_argument("--no-viz", action="store_true")
    args = ap.parse_args(argv)

    os.environ.setdefault("BIOC_STORAGE_PATH", "/tmp/rsnn3_bioc")
    os.environ.setdefault("PYTHONHASHSEED", str(args.seed))

    # Reserve real stdout for NDJSON protocol; redirect stray prints to chat.log
    proto_out = sys.stdout
    model_path = args.model.resolve()
    chat_dir = model_path.parent / "chat"
    chat_dir.mkdir(parents=True, exist_ok=True)
    log_path = chat_dir / "chat.log"
    logging.basicConfig(
        filename=str(log_path),
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        force=True,
    )

    viz_server = None
    viz_url = None
    if not args.no_viz:
        viz_server = _start_viz_thread(model_path, args.viz_host, args.viz_port)
        if viz_server is not None:
            viz_url = f"http://{args.viz_host}:{args.viz_port}"

    with open(log_path, "a", encoding="utf-8") as log_fh:
        with contextlib.redirect_stdout(log_fh), contextlib.redirect_stderr(log_fh):
            os.chdir(chat_dir)
            from runtime.chat import ChatSession, _quiet_logs
            chat_args = SimpleNamespace(
                seed=args.seed, mrc=False, iala_filter=None,
                save_every=args.save_every, json=False,
            )
            session = ChatSession(model_path, chat_args)
            _quiet_logs()
            session._write_live_viz_snapshot(None)

        assimilator = getattr(session.loop, "assimilator", None)
        catalog = list(assimilator.assimilated_catalog.values()) if assimilator is not None else []
        _emit(proto_out, {
            "type": "ready",
            "model": str(model_path),
            "viz_url": viz_url,
            "load_info": session.load_info,
            "state": session.state(),
            "assimilated_models": catalog,
        })

        try:
            for raw_line in sys.stdin:
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    req = json.loads(line)
                except json.JSONDecodeError as exc:
                    _emit(proto_out, {"type": "error", "error": f"invalid JSON: {exc}"})
                    continue

                cmd = str(req.get("cmd", "")).lower()
                try:
                    with contextlib.redirect_stdout(log_fh), contextlib.redirect_stderr(log_fh):
                        if cmd == "quit":
                            break
                        elif cmd == "turn":
                            text = str(req.get("text", "")).strip()
                            if not text:
                                _emit(proto_out, {"type": "error", "error": "empty turn text"})
                                continue
                            out = session.turn(text)
                            rec = out["record"]
                            eng_out = session.loop._engine_out or {}
                            assim_used = list(eng_out.get("assimilated_weights_used") or [])
                            reg_map = getattr(getattr(session.loop.engine, "weight_registry", None), "_weights", {}) or {}
                            assim_total = sum(1 for k in reg_map if k.startswith("assimilated_"))
                            _emit(proto_out, {
                                "type": "turn_result",
                                "assimilated": {
                                    "active": len(assim_used),
                                    "total": assim_total,
                                    "influence_norm": float(eng_out.get("assimilated_influence_norm", 0.0)),
                                    "top_layer": assim_used[0] if assim_used else None,
                                },
                                "turn": out["turn"],
                                "text": out["text"],
                                "reply": out["reply"],
                                "native_voice": out["native_voice"],
                                "triaxial": {
                                    "ere": rec.get("ere"),
                                    "rbu": rec.get("rbu"),
                                    "es": rec.get("es"),
                                    "mode": rec.get("cognitive_mode"),
                                    "breath": rec.get("breath_phase"),
                                    "quality": rec.get("reflection_quality"),
                                    "ethical_alignment": rec.get("ethical_alignment"),
                                    "severity": rec.get("contradiction_severity"),
                                    "drive": rec.get("motivation_drive"),
                                },
                                "bvt2": rec.get("bvt2_volition") or {},
                                "rwa_self_mod": rec.get("rwa_self_mod") or {},
                                "ethical_decision": out.get("ethical_decision"),
                                "lqt": out["lqt"],
                                "seconds": out["seconds"],
                                "state": session.state(),
                            })
                        elif cmd == "state":
                            _emit(proto_out, {"type": "state", "state": session.state(), "viz_url": viz_url})
                        elif cmd == "save":
                            _emit(proto_out, {"type": "saved", "info": session.save()})
                        elif cmd == "teach":
                            target = str(req.get("target", "")).strip()
                            repeats = int(req.get("repeats", 4))
                            res = session.teach_voice(target, repeats=repeats)
                            _emit(proto_out, {"type": "taught", "result": res})
                        elif cmd == "assimilate":
                            mpath = str(req.get("path", "")).strip()
                            mlayers = int(req.get("max_layers", 16))
                            entry = session.loop.assimilate_external_model(mpath, max_layers=mlayers)
                            live = session.collect(session.loop.engine, session.loop.iala, session.loop.bayes, session.loop.motivation)
                            sync = session.um.sync(live, keep=session.dormant)
                            session._write_live_viz_snapshot(None)
                            _emit(proto_out, {"type": "assimilated", "entry": entry, "lqt": sync})
                        elif cmd == "subversion":
                            sname = str(req.get("name", "")).strip()
                            cap = req.get("capability")
                            caps = [str(cap)] if cap else None
                            manifest = session.loop.deploy_subversion(sname, capabilities=caps)
                            _emit(proto_out, {"type": "subversion", "manifest": manifest})
                        elif cmd == "rollback":
                            n = int(req.get("n", 1))
                            res = session.rollback(n)
                            _emit(proto_out, {"type": "rolled_back", "result": res})
                        else:
                            _emit(proto_out, {"type": "error", "error": f"unknown cmd: {cmd}"})
                except Exception as exc:
                    _emit(proto_out, {"type": "error", "cmd": cmd, "error": str(exc)})
        finally:
            with contextlib.redirect_stdout(log_fh), contextlib.redirect_stderr(log_fh):
                save_info = session.close()
            if viz_server is not None:
                viz_server.shutdown()
                viz_server.server_close()
            _emit(proto_out, {"type": "closed", "save": save_info})

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
