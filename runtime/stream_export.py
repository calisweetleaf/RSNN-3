#!/usr/bin/env python3
"""Resumable streaming feeder for ChatGPT export shards (conversations-*.json) into RSNN-3.

Streams full conversations shard-by-shard in read-only mode (never copying or truncating
the export), normalizes multi-byte typographic punctuation to clean ASCII for Utf8Codec,
feeds every turn through the full live cognitive loop (5D RTA T_R, T_E, T_M, RCF, BVT-2,
IALA, RSL, RWA, LQT), and consolidates ONLY IALA-admitted turns into the native byte-level
RecursiveTextGenerator using an Algorithm-R reservoir replay pool so language generalizes
without catastrophic forgetting.

Usage:
    python3 -m runtime.stream_export \
      --model /home/daeron/ARNE-Labs/RSNN-3/runtime/runs/rosemary_live_v3/model.lqt \
      --export-dir /home/daeron/ARNE-Labs/May-2026-to-November-2026-ChatGPT-export \
      --max-turns 200 --consolidate-every 16 --voice-updates 12
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import signal
import sys
import time
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, Iterator, List, Optional, Tuple

import torch

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


_ASCII_PUNCT = str.maketrans({
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2013": "-",
    "\u2014": "-",
    "\u2011": "-",
    "\u2026": "...",
    "\u00a0": " ",
    "\u202f": " ",
})


def clean_utf8_for_codec(text: str) -> str:
    """Normalize multi-byte typographic punctuation to clean ASCII/UTF-8 so raw byte
    decoding in Utf8Codec never emits stray U+FFFD replacement characters."""
    s = text.translate(_ASCII_PUNCT)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def chunk_text_by_bytes(text: str, max_bytes: int = 340) -> List[str]:
    """Split long passages cleanly on sentence/whitespace boundaries so full
    conversations stream without truncation while fitting VoiceConfig.max_bytes."""
    cleaned = clean_utf8_for_codec(text)
    if not cleaned:
        return []
    if len(cleaned.encode("utf-8")) <= max_bytes:
        return [cleaned]
    chunks: List[str] = []
    # Split on paragraphs/sentences first, then pack into <= max_bytes windows
    pieces = re.split(r"(?<=[.!?])\s+|\n+", cleaned)
    cur = ""
    for piece in pieces:
        piece = piece.strip()
        if not piece:
            continue
        candidate = f"{cur} {piece}".strip() if cur else piece
        if len(candidate.encode("utf-8")) <= max_bytes:
            cur = candidate
        else:
            if cur:
                chunks.append(cur)
            # If single piece still exceeds max_bytes, slice on spaces
            if len(piece.encode("utf-8")) <= max_bytes:
                cur = piece
            else:
                words = piece.split()
                cur = ""
                for w in words:
                    cand_w = f"{cur} {w}".strip() if cur else w
                    if len(cand_w.encode("utf-8")) <= max_bytes:
                        cur = cand_w
                    else:
                        if cur:
                            chunks.append(cur)
                        cur = w[:max_bytes]
    if cur:
        chunks.append(cur)
    return chunks


def _extract_linear_messages(conv: Dict[str, Any]) -> List[Tuple[str, str]]:
    """Walk a ChatGPT export conversation tree from current_node back to root and
    return chronological (role, text) pairs."""
    mapping = conv.get("mapping") or {}
    if not isinstance(mapping, dict) or not mapping:
        return []
    node_id = conv.get("current_node")
    if not node_id or node_id not in mapping:
        # Fallback: pick leaf node with latest create_time
        leaves = [k for k, v in mapping.items() if not (v or {}).get("children")]
        node_id = leaves[-1] if leaves else next(iter(mapping))

    chain: List[Dict[str, Any]] = []
    seen = set()
    while node_id and node_id in mapping and node_id not in seen:
        seen.add(node_id)
        node = mapping[node_id] or {}
        chain.append(node)
        node_id = node.get("parent")
    chain.reverse()

    msgs: List[Tuple[str, str]] = []
    for node in chain:
        msg = node.get("message")
        if not isinstance(msg, dict):
            continue
        role = str(((msg.get("author") or {}).get("role")) or "").lower()
        if role not in ("user", "assistant"):
            continue
        content = msg.get("content") or {}
        parts = content.get("parts") if isinstance(content, dict) else None
        if not isinstance(parts, list):
            continue
        text_parts = [p for p in parts if isinstance(p, str) and p.strip()]
        if not text_parts:
            continue
        joined = clean_utf8_for_codec("\n".join(text_parts))
        if len(joined) >= 2:
            msgs.append((role, joined))
    return msgs


def iter_export_turns(
    export_dir: Path,
    start_shard: int = 0,
    start_conv: int = 0,
    start_pair: int = 0,
    max_chunk_bytes: int = 340,
) -> Iterator[Dict[str, Any]]:
    """Stream (user_chunk, assistant_chunk) turns shard-by-shard from conversations-*.json."""
    shards = sorted(export_dir.glob("conversations-*.json"))
    if not shards:
        single = export_dir / "conversations.json"
        if single.exists():
            shards = [single]
    if not shards:
        raise FileNotFoundError(f"No conversations-*.json found in {export_dir}")

    for s_idx in range(start_shard, len(shards)):
        shard_path = shards[s_idx]
        data = json.loads(shard_path.read_text(encoding="utf-8", errors="ignore"))
        if not isinstance(data, list):
            continue
        c_start = start_conv if s_idx == start_shard else 0
        for c_idx in range(c_start, len(data)):
            conv = data[c_idx]
            if not isinstance(conv, dict):
                continue
            title = str(conv.get("title") or f"conv_{c_idx}")[:80]
            msgs = _extract_linear_messages(conv)
            pairs: List[Tuple[str, str]] = []
            i = 0
            while i < len(msgs) - 1:
                if msgs[i][0] == "user" and msgs[i + 1][0] == "assistant":
                    u_chunks = chunk_text_by_bytes(msgs[i][1], max_bytes=max_chunk_bytes)
                    a_chunks = chunk_text_by_bytes(msgs[i + 1][1], max_bytes=max_chunk_bytes)
                    if u_chunks and a_chunks:
                        # Stream every chunk of the full assistant response paired with its user context
                        for ci, a_ch in enumerate(a_chunks):
                            u_ch = u_chunks[min(ci, len(u_chunks) - 1)]
                            pairs.append((u_ch, a_ch))
                    i += 2
                else:
                    i += 1
            p_start = start_pair if (s_idx == start_shard and c_idx == c_start) else 0
            for p_idx in range(p_start, len(pairs)):
                yield {
                    "shard_idx": s_idx,
                    "shard_name": shard_path.name,
                    "conv_idx": c_idx,
                    "pair_idx": p_idx,
                    "title": title,
                    "prompt": pairs[p_idx][0],
                    "target": pairs[p_idx][1],
                }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Stream full ChatGPT export shards into RSNN-3 with reservoir replay")
    ap.add_argument("--model", type=Path, default=REPO_ROOT / "runtime/runs/rosemary_live_v3/model.lqt")
    ap.add_argument("--export-dir", type=Path,
                    default=Path("/home/daeron/ARNE-Labs/May-2026-to-November-2026-ChatGPT-export"))
    ap.add_argument("--max-turns", type=int, default=200,
                    help="Max streamed turns in this session (0 = stream until Ctrl+C / end of export)")
    ap.add_argument("--consolidate-every", type=int, default=16,
                    help="Run IALA-gated reservoir voice consolidation + LQT save every N turns")
    ap.add_argument("--voice-updates", type=int, default=12,
                    help="Shuffled mini-batch epochs over the reservoir pool at each consolidation")
    ap.add_argument("--reservoir-size", type=int, default=256,
                    help="Algorithm-R reservoir replay capacity across the full stream")
    ap.add_argument("--reset-cursor", action="store_true", help="Start from shard 0, conv 0, pair 0")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args(argv)

    os.environ.setdefault("BIOC_STORAGE_PATH", "/tmp/rsnn3_bioc")
    random.seed(args.seed)
    model_path = args.model.resolve()
    cursor_path = model_path.parent / "stream_cursor.json"

    cursor = {"shard_idx": 0, "conv_idx": 0, "pair_idx": 0, "total_streamed": 0, "total_admitted": 0}
    if cursor_path.exists() and not args.reset_cursor:
        try:
            cursor.update(json.loads(cursor_path.read_text(encoding="utf-8")))
        except Exception:
            pass

    stop_requested = False

    def _handle_sig(signum, frame):
        nonlocal stop_requested
        stop_requested = True
        print("\n[stream_export] Interrupt received — finishing current turn and saving model.lqt cleanly...", flush=True)

    signal.signal(signal.SIGINT, _handle_sig)
    signal.signal(signal.SIGTERM, _handle_sig)

    from runtime.chat import ChatSession
    from runtime.train_on_self import _extract_turn_telemetry

    chat_args = SimpleNamespace(seed=args.seed, mrc=False, iala_filter=None, save_every=0, json=False)
    session = ChatSession(model_path, chat_args)

    reservoir: List[Tuple[torch.Tensor, str]] = []
    admitted_seen = 0
    streamed_this_run = 0
    losses: List[float] = []
    t0 = time.time()

    def _consolidate_and_save(tag: str) -> Dict[str, Any]:
        if reservoir and args.voice_updates > 0:
            voice = session.loop.engine.native_voice
            voice.train()
            pool = list(reservoir)
            batch_size = min(16, len(pool))
            for _ in range(max(1, args.voice_updates)):
                random.shuffle(pool)
                for start in range(0, len(pool), batch_size):
                    batch = pool[start:start + batch_size]
                    states = torch.cat([item[0] for item in batch], dim=0)
                    targets = [item[1] for item in batch]
                    session.voice_optimizer.zero_grad(set_to_none=True)
                    learned = voice.loss(states, targets)
                    learned["loss"].backward()
                    torch.nn.utils.clip_grad_norm_(voice.parameters(), 1.0)
                    session.voice_optimizer.step()
                    voice.note_training(len(batch), float(learned["loss"].detach()))
                    losses.append(float(learned["loss"].detach()))
            voice.eval()
        live = session.collect(session.loop.engine, session.loop.iala, session.loop.bayes, session.loop.motivation)
        sync = session.um.sync(live, keep=session.dormant)
        session.loop.rsei.notify_lqt_sync(sync, bool(session.um.model.verify_edit_log()))
        session._write_live_viz_snapshot(None)
        save_info = session.save()
        cursor_path.write_text(json.dumps(cursor, indent=2), encoding="utf-8")
        last_loss = losses[-1] if losses else None
        print(
            f"[stream_export] checkpoint ({tag}): streamed={cursor['total_streamed']} "
            f"admitted={cursor['total_admitted']} reservoir={len(reservoir)} "
            f"loss={f'{last_loss:.4f}' if last_loss is not None else 'n/a'} "
            f"edit_log={save_info.get('edit_log_entries')} verify={save_info.get('verify_edit_log')}",
            flush=True,
        )
        return save_info

    try:
        stream = iter_export_turns(
            args.export_dir,
            start_shard=int(cursor["shard_idx"]),
            start_conv=int(cursor["conv_idx"]),
            start_pair=int(cursor["pair_idx"]),
        )
        for item in stream:
            if stop_requested:
                break
            turn_out = session.turn(item["prompt"])
            tel = _extract_turn_telemetry(turn_out)
            admitted = tel["iala_admitted"]
            streamed_this_run += 1
            cursor["total_streamed"] = int(cursor["total_streamed"]) + 1
            cursor["shard_idx"] = item["shard_idx"]
            cursor["conv_idx"] = item["conv_idx"]
            cursor["pair_idx"] = item["pair_idx"] + 1

            if admitted:
                cursor["total_admitted"] = int(cursor["total_admitted"]) + 1
                admitted_seen += 1
                state = session.loop._engine_out["voice_state"].detach().cpu()
                pair = (state, item["target"])
                # Algorithm-R reservoir sampling across the entire stream
                if len(reservoir) < args.reservoir_size:
                    reservoir.append(pair)
                else:
                    j = random.randrange(admitted_seen)
                    if j < args.reservoir_size:
                        reservoir[j] = pair

            print(
                f"  [stream #{streamed_this_run} | {item['shard_name']} c={item['conv_idx']} p={item['pair_idx']}] "
                f"admitted={admitted} | in={item['prompt'][:65]!r} | out={str(turn_out.get('reply', ''))[:65]!r}",
                flush=True,
            )

            if streamed_this_run % max(1, args.consolidate_every) == 0:
                _consolidate_and_save(f"turn_{streamed_this_run}")

            if args.max_turns > 0 and streamed_this_run >= args.max_turns:
                break

        _consolidate_and_save("final")
        print(
            f"[stream_export] Done: {streamed_this_run} turns streamed in {time.time() - t0:.1f}s "
            f"(cursor saved to {cursor_path})",
            flush=True,
        )
    finally:
        session.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
