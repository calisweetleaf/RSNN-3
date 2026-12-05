#!/usr/bin/env python3
"""Live real-time browser telemetry visualizer for RSNN-3 / Rosemary.

Usage:
    python3 -m runtime.viz.live_server --model runtime/runs/rosemary_live_v3/model.lqt --port 8765

Polls ``<model_dir>/chat/live_state.json`` and ``<model_dir>/chat/live_history.jsonl``
(falling back to ``<model_dir>/metrics.jsonl`` and ``<model_dir>/chat/transcript.jsonl``)
every 500ms so you can record both the interactive terminal chat and the live
RCF / BVT-2 / LQT / RWA / Breath / Sovereignty telemetry side by side.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List


HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>RSNN-3 // Rosemary Live Cognitive Telemetry</title>
<style>
  :root {
    --bg: #070b12; --panel: #0f1623; --border: #1e2a3d;
    --fg: #e2e8f0; --muted: #7b8ba4;
    --ere: #38bdf8; --rbu: #a78bfa; --es: #34d399;
    --vol: #fb923c; --warn: #f87171; --gold: #facc15;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: var(--bg); color: var(--fg);
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    padding: 16px; line-height: 1.4;
  }
  header {
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 14px;
  }
  .title { font-size: 16px; font-weight: 700; letter-spacing: 0.06em; color: var(--ere); }
  .sub { font-size: 11px; color: var(--muted); margin-top: 2px; }
  .pill {
    display: inline-block; padding: 3px 9px; border-radius: 999px; font-size: 11px;
    border: 1px solid var(--border); background: #101b2d; margin-left: 6px;
  }
  .pill.ok { border-color: #15803d; color: var(--es); }
  .pill.breath { border-color: #0369a1; color: var(--ere); }
  .grid {
    display: grid; grid-template-columns: repeat(12, 1fr); gap: 12px;
  }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 8px;
    padding: 12px;
  }
  .card h2 {
    font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--muted); margin-bottom: 8px; display: flex; justify-content: space-between;
  }
  .span-4 { grid-column: span 4; }
  .span-6 { grid-column: span 6; }
  .span-8 { grid-column: span 8; }
  .span-12 { grid-column: span 12; }
  .kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
  .kpi { background: #0a101b; border: 1px solid var(--border); border-radius: 6px; padding: 8px; }
  .kpi .lbl { font-size: 10px; color: var(--muted); text-transform: uppercase; }
  .kpi .val { font-size: 18px; font-weight: 700; margin-top: 2px; }
  canvas { width: 100%; height: 190px; display: block; background: #0a101b; border-radius: 6px; }
  .feed { max-height: 260px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; }
  .msg { background: #0a101b; border: 1px solid var(--border); border-radius: 6px; padding: 8px 10px; font-size: 12px; }
  .msg .u { color: var(--gold); margin-bottom: 4px; }
  .msg .r { color: var(--fg); white-space: pre-wrap; }
  .msg .m { color: var(--muted); font-size: 10px; margin-top: 4px; }
  .legend { font-size: 10px; color: var(--muted); display: flex; gap: 12px; margin-top: 6px; }
  .dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; }
  .chip {
    display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px;
    background: #132035; border: 1px solid var(--border); margin: 2px 4px 2px 0;
  }
</style>
</head>
<body>
<header>
  <div>
    <div class="title">RSNN-3 // ROSEMARY LIVE TELEMETRY</div>
    <div class="sub" id="modelPath">loading model...</div>
  </div>
  <div>
    <span class="pill breath" id="breathBadge">BREATH: --</span>
    <span class="pill" id="modeBadge">MODE: --</span>
    <span class="pill ok" id="verifyBadge">LQT EDIT LOG: --</span>
  </div>
</header>

<div class="grid">
  <div class="card span-12">
    <div class="kpis">
      <div class="kpi"><div class="lbl">RCF Triaxial (ERE / RBU / ES)</div><div class="val" id="kpiTriaxial" style="color:var(--ere)">--</div></div>
      <div class="kpi"><div class="lbl">BVT-2 Volition V* / β / Cohesion</div><div class="val" id="kpiVolition" style="color:var(--vol)">--</div></div>
      <div class="kpi"><div class="lbl">LQT Tensors / Edit Log / Liquid Params</div><div class="val" id="kpiLqt" style="color:var(--es)">--</div></div>
      <div class="kpi"><div class="lbl">Native Voice (RTG) Loss / Steps</div><div class="val" id="kpiVoice" style="color:var(--rbu)">--</div></div>
    </div>
  </div>

  <div class="card span-6">
    <h2><span>RCF Fiber Bundle Trajectory (rcf_core.py)</span><span id="triaxialCount">0 pts</span></h2>
    <canvas id="triaxialChart" width="640" height="190"></canvas>
    <div class="legend">
      <span><span class="dot" style="background:var(--ere)"></span>ERE (Ethical Base)</span>
      <span><span class="dot" style="background:var(--rbu)"></span>RBU (Epistemic Fiber)</span>
      <span><span class="dot" style="background:var(--es)"></span>ES (Eigenstate)</span>
      <span><span class="dot" style="background:var(--gold)"></span>Reflection Quality</span>
    </div>
  </div>

  <div class="card span-6">
    <h2><span>BVT-2 Liquid Volition &amp; LQT Self-Modification</span><span id="volCount">0 pts</span></h2>
    <canvas id="volitionChart" width="640" height="190"></canvas>
    <div class="legend">
      <span><span class="dot" style="background:var(--vol)"></span>V* Volitional Momentum</span>
      <span><span class="dot" style="background:var(--ere)"></span>β Coherence Stiffness</span>
      <span><span class="dot" style="background:var(--es)"></span>Ethical Cohesion</span>
      <span><span class="dot" style="background:var(--warn)"></span>URSMIF Severity</span>
    </div>
  </div>

  <div class="card span-8">
    <h2><span>Live Conversation &amp; Native Voice Feed</span><span id="turnCounter">turns: 0</span></h2>
    <div class="feed" id="feed"></div>
  </div>

  <div class="card span-4">
    <h2><span>RWA Instruction Set &amp; Assimilated Models</span></h2>
    <div style="font-size:11px; color:var(--muted); margin-bottom:6px;">Active Self-Modified RWA Targets:</div>
    <div id="rwaChips" style="margin-bottom:10px;"></div>
    <div style="font-size:11px; color:var(--muted); margin-bottom:6px;">Cannibalized / Assimilated Models:</div>
    <div id="assimChips" style="margin-bottom:10px;"></div>
    <div style="font-size:11px; color:var(--muted); margin-bottom:4px;">Memory &amp; IALA Substrate:</div>
    <div id="memStats" style="font-size:12px;">--</div>
  </div>
</div>

<script>
function drawLines(canvasId, series, yMin, yMax) {
  const c = document.getElementById(canvasId);
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height, pad = 26;
  ctx.clearRect(0, 0, W, H);
  ctx.strokeStyle = '#1b2638'; ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const y = pad + (H - 2 * pad) * (i / 4);
    ctx.beginPath(); ctx.moveTo(pad, y); ctx.lineTo(W - 10, y); ctx.stroke();
    const val = (yMax - (yMax - yMin) * (i / 4)).toFixed(2);
    ctx.fillStyle = '#64748b'; ctx.font = '10px monospace';
    ctx.fillText(val, 2, y + 3);
  }
  const n = Math.max(...series.map(s => s.data.length), 1);
  if (n < 1) return;
  for (const s of series) {
    if (!s.data.length) continue;
    ctx.strokeStyle = s.color; ctx.lineWidth = 2;
    ctx.beginPath();
    s.data.forEach((v, i) => {
      const x = pad + (W - pad - 12) * (n === 1 ? 0.5 : i / (n - 1));
      const clamped = Math.max(yMin, Math.min(yMax, Number(v) || 0));
      const y = H - pad - (H - 2 * pad) * ((clamped - yMin) / Math.max(yMax - yMin, 1e-6));
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    });
    ctx.stroke();
  }
}

async function poll() {
  try {
    const r = await fetch('/api/state');
    const d = await r.json();
    document.getElementById('modelPath').textContent = d.model || '--';
    const st = d.state || {};
    const lat = d.latest || {};
    const hist = d.history || [];

    document.getElementById('breathBadge').textContent = 'BREATH: ' + (lat.breath_phase || st.breath_phase || '--');
    document.getElementById('modeBadge').textContent = 'MODE: ' + (lat.cognitive_mode || '--');
    const ok = st.verify_edit_log !== false;
    document.getElementById('verifyBadge').textContent = 'LQT EDIT LOG: ' + (ok ? 'VERIFIED' : 'CHECK');

    document.getElementById('kpiTriaxial').textContent =
      `${(lat.ere||0).toFixed(3)} / ${(lat.rbu||0).toFixed(3)} / ${(lat.es||0).toFixed(3)}`;
    document.getElementById('kpiVolition').textContent =
      `${(lat.bvt2_v_star||0).toFixed(3)} / ${(lat.bvt2_beta||0).toFixed(2)} / ${(lat.bvt2_cohesion||0).toFixed(3)}`;
    document.getElementById('kpiLqt').textContent =
      `${st.tensors||0} / ${st.edit_log_entries||0} / ${st.bayesian_parameters||0}`;
    const nv = st.native_voice || {};
    document.getElementById('kpiVoice').textContent =
      `${(nv.last_training_loss||0).toFixed(3)} (${nv.training_steps||0} steps)`;

    const slice = hist.slice(-60);
    document.getElementById('triaxialCount').textContent = `${slice.length} pts`;
    document.getElementById('volCount').textContent = `${slice.length} pts`;
    drawLines('triaxialChart', [
      { color: '#38bdf8', data: slice.map(p => p.ere) },
      { color: '#a78bfa', data: slice.map(p => p.rbu) },
      { color: '#34d399', data: slice.map(p => p.es) },
      { color: '#facc15', data: slice.map(p => p.quality) },
    ], 0, 1);
    drawLines('volitionChart', [
      { color: '#fb923c', data: slice.map(p => p.bvt2_v_star) },
      { color: '#38bdf8', data: slice.map(p => p.bvt2_beta) },
      { color: '#34d399', data: slice.map(p => p.bvt2_cohesion) },
      { color: '#f87171', data: slice.map(p => p.severity) },
    ], 0, 1);

    const rwa = lat.rwa_updated || ['thought_processor', 'ethical_aligner', 'meta_cognitive_core'];
    document.getElementById('rwaChips').innerHTML = rwa.map(k => `<span class="chip">${k}</span>`).join('');
    const assim = d.assimilated_models || [];
    document.getElementById('assimChips').innerHTML = assim.length
      ? assim.map(a => `<span class="chip">${a.alias} (${a.layers_assimilated} RWA)</span>`).join('')
      : '<span class="chip" style="color:var(--muted)">none yet (use /assimilate)</span>';
    document.getElementById('memStats').textContent =
      `IALA entities: ${st.iala_entities||0} | RWA store: ${st.iala_rwa_store||0} | RSL records: ${st.rsl_records||0} | Evo cycles: ${st.evolution_cycles||0}`;

    const turns = (d.transcript || []).slice(-12).reverse();
    document.getElementById('turnCounter').textContent = `turns: ${st.turns_total || turns.length}`;
    document.getElementById('feed').innerHTML = turns.map(t => `
      <div class="msg">
        <div class="u">[turn ${t.turn}] you &gt; ${t.user || t.text || ''}</div>
        <div class="r">${t.reply || ''}</div>
        <div class="m">breath=${t.breath_phase || (t.record&&t.record.breath_phase) || '--'} | lqt_ops=${t.lqt_ops ?? (t.lqt&&t.lqt.ops) ?? 0}</div>
      </div>
    `).join('') || '<div class="msg" style="color:var(--muted)">Waiting for first terminal chat turn...</div>';
  } catch (e) {}
}
poll();
setInterval(poll, 500);
</script>
</body>
</html>
"""


def _sanitize_json(obj: Any) -> Any:
    """Recursively replace NaN/Inf floats with None so output is strict RFC 8259 JSON for browsers."""
    import math
    if isinstance(obj, float):
        return obj if math.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: _sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitize_json(v) for v in obj]
    return obj


def _read_jsonl(path: Path, limit: int = 200) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    out: List[Dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines()[-limit:]:
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return out


def collect_state(model_path: Path) -> Dict[str, Any]:
    run_dir = model_path.parent
    chat_dir = run_dir / "chat"
    snap_path = chat_dir / "live_state.json"
    hist_path = chat_dir / "live_history.jsonl"
    transcript_path = chat_dir / "transcript.jsonl"
    metrics_path = run_dir / "metrics.jsonl"
    catalog_path = chat_dir / "assimilated" / "assimilated_catalog.json"

    payload: Dict[str, Any] = {
        "model": str(model_path),
        "updated_at": time.time(),
        "state": {},
        "latest": {},
        "history": [],
        "transcript": [],
        "assimilated_models": [],
    }
    if snap_path.exists():
        try:
            payload.update(json.loads(snap_path.read_text(encoding="utf-8")))
        except Exception:
            pass

    history = _read_jsonl(hist_path, limit=200)
    if not history and metrics_path.exists():
        for r in _read_jsonl(metrics_path, limit=200):
            bvt2 = r.get("bvt2_volition") or {}
            history.append({
                "turn": r.get("step", 0),
                "ere": r.get("ere", 0.0),
                "rbu": r.get("rbu", 0.0),
                "es": r.get("es", 0.0),
                "quality": r.get("reflection_quality", 0.0),
                "severity": r.get("contradiction_severity", 0.0),
                "breath_phase": r.get("breath_phase", "INHALE"),
                "cognitive_mode": r.get("cognitive_mode", "CREATIVE"),
                "bvt2_beta": bvt2.get("coherence_stiffness_beta", 0.5),
                "bvt2_v_star": bvt2.get("volitional_momentum_v_star", 0.0),
                "bvt2_cohesion": bvt2.get("ethical_cohesion", 1.0),
            })
    payload["history"] = history
    if not payload.get("latest") and history:
        payload["latest"] = history[-1]
    payload["transcript"] = [
        {
            "turn": t.get("turn"),
            "text": t.get("text", ""),
            "reply": t.get("reply", ""),
            "breath_phase": (t.get("record") or {}).get("breath_phase"),
            "lqt_ops": (t.get("lqt") or {}).get("ops", 0),
        }
        for t in _read_jsonl(transcript_path, limit=20)
    ]
    if not payload.get("assimilated_models") and catalog_path.exists():
        try:
            payload["assimilated_models"] = list(json.loads(catalog_path.read_text(encoding="utf-8")).values())
        except Exception:
            pass
    return _sanitize_json(payload)


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Live RSNN-3 / Rosemary telemetry visualizer")
    ap.add_argument("--model", type=Path, required=True, help="Path to model.lqt being talked to")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8788)
    args = ap.parse_args(argv)
    model_path = args.model.resolve()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *a: Any) -> None:
            return

        def do_GET(self) -> None:
            if self.path.startswith("/api/state"):
                body = json.dumps(collect_state(model_path), default=str, allow_nan=False).encode("utf-8")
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

    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"RSNN-3 Live Viz serving http://{args.host}:{args.port} for {model_path}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
