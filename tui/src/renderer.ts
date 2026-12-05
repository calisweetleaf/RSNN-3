const BOLD = '\x1b[1m';
const DIM = '\x1b[2m';
const CYAN = '\x1b[36m';
const GREEN = '\x1b[32m';
const YELLOW = '\x1b[33m';
const MAGENTA = '\x1b[35m';
const GRAY = '\x1b[90m';
const RESET = '\x1b[0m';

export interface TurnResultEvent {
  type: 'turn_result';
  turn: number;
  text: string;
  reply: string;
  native_voice?: { ready?: boolean; confidence?: number; training_steps?: number };
  triaxial?: {
    ere?: number; rbu?: number; es?: number;
    mode?: string; breath?: string; quality?: number;
    ethical_alignment?: number; severity?: number; drive?: number;
  };
  bvt2?: {
    coherence_stiffness_beta?: number;
    volitional_momentum_v_star?: number;
    ethical_cohesion?: number;
    liquid_parameter_count?: number;
  };
  rwa_self_mod?: {
    rwa_updated?: string[];
    rwa_mod_strength?: number;
  };
  assimilated?: {
    active?: number;
    total?: number;
    influence_norm?: number;
    top_layer?: string | null;
  };
  ethical_decision?: {
    accepted?: boolean;
    acceptance_probability?: number;
    threshold?: number;
  } | null;
  lqt?: {
    ops?: number; edited?: number; attached?: number; detached?: number;
    edit_log_before?: number; edit_log_after?: number;
    tensors?: number; verify_edit_log?: boolean;
  };
  seconds?: { recall?: number; step?: number; sync?: number; total?: number };
}

function fmt(n: number | undefined, d = 3): string {
  return typeof n === 'number' && Number.isFinite(n) ? n.toFixed(d) : '--';
}

export function renderTurnResult(ev: TurnResultEvent): void {
  const t = ev.triaxial || {};
  const b = ev.bvt2 || {};
  const rwa = ev.rwa_self_mod || {};
  const lqt = ev.lqt || {};
  const ed = ev.ethical_decision;
  const s = ev.seconds || {};

  console.log(`${GRAY}┌─ [turn ${ev.turn}] ${BOLD}Cognitive Cycle${RESET} ${DIM}(${fmt(s.total, 2)}s = recall ${fmt(s.recall, 2)} + step ${fmt(s.step, 2)} + lqt_sync ${fmt(s.sync, 2)})${RESET}`);
  console.log(`${GRAY}├─${RESET} ${CYAN}RCF Triaxial${RESET}   ERE=${fmt(t.ere)}  RBU=${fmt(t.rbu)}  ES=${fmt(t.es)}  ${DIM}mode=${t.mode ?? '--'}  breath=${t.breath ?? '--'}  q=${fmt(t.quality)}${RESET}`);
  console.log(`${GRAY}├─${RESET} ${YELLOW}BVT-2 Volition${RESET} V*=${fmt(b.volitional_momentum_v_star)}  β=${fmt(b.coherence_stiffness_beta)}  cohesion=${fmt(b.ethical_cohesion)}  ${DIM}severity=${fmt(t.severity)}  liquid_params=${b.liquid_parameter_count ?? '--'}${RESET}`);
  if (ed) {
    const verdict = ed.accepted ? `${GREEN}ADMITTED${RESET}` : `${YELLOW}REJECTED${RESET}`;
    console.log(`${GRAY}├─${RESET} ${MAGENTA}IALA Autonomy${RESET}  ${verdict} ${DIM}(p=${fmt(ed.acceptance_probability)} vs θ=${fmt(ed.threshold)}) — Monet chose whether to learn this turn${RESET}`);
  }
  const assim = ev.assimilated;
  if (assim && (assim.total ?? 0) > 0) {
    console.log(`${GRAY}├─${RESET} ${CYAN}Assimilated${RESET}    active=${assim.active ?? 0}/${assim.total ?? 0}  influence=${fmt(assim.influence_norm)}  ${DIM}top=${assim.top_layer ?? '--'}${RESET}`);
  }
  const rwaList = (rwa.rwa_updated || []).join(', ') || 'none';
  console.log(`${GRAY}└─${RESET} ${GREEN}LQT + RWA Mod${RESET}  ops=${lqt.ops ?? 0} (edited=${lqt.edited ?? 0}, attached=${lqt.attached ?? 0})  log=${lqt.edit_log_before ?? 0}→${lqt.edit_log_after ?? 0}  verify=${lqt.verify_edit_log ? GREEN + 'TRUE' + RESET : 'FALSE'}  ${DIM}RWA=[${rwaList}]${RESET}`);
  console.log('');
  console.log(`  ${BOLD}${MAGENTA}Monet ›${RESET} ${ev.reply}`);
  console.log('');
}
