const CYAN = '\x1b[36m';
const MAGENTA = '\x1b[35m';
const GREEN = '\x1b[32m';
const DIM = '\x1b[2m';
const BOLD = '\x1b[1m';
const RESET = '\x1b[0m';
const GRAY = '\x1b[90m';

export interface ReadyInfo {
  model: string;
  viz_url: string | null;
  state: {
    tensors?: number;
    edit_log_entries?: number;
    verify_edit_log?: boolean;
    bayesian_parameters?: number;
    breath_phase?: string;
    native_voice?: { ready?: boolean; training_steps?: number; last_training_loss?: number };
  };
  assimilated_models?: Array<{ alias: string; layers_assimilated: number }>;
}

export function renderBanner(info: ReadyInfo): void {
  const w = Math.min(process.stdout.columns || 76, 76);
  const bar = GRAY + '─'.repeat(w) + RESET;
  console.log('');
  console.log(CYAN + BOLD + '  ██████╗  ██████╗ ███████╗███████╗███╗   ███╗ █████╗ ██████╗ ██╗   ██╗' + RESET);
  console.log(CYAN + BOLD + '  ██╔══██╗██╔═══██╗██╔════╝██╔════╝████╗ ████║██╔══██╗██╔══██╗╚██╗ ██╔╝' + RESET);
  console.log(MAGENTA + BOLD + '  ██████╔╝██║   ██║███████╗█████╗  ██╔████╔██║███████║██████╔╝ ╚████╔╝ ' + RESET);
  console.log(MAGENTA + BOLD + '  ██╔══██╗██║   ██║╚════██║██╔══╝  ██║╚██╔╝██║██╔══██║██╔══██╗  ╚██╔╝  ' + RESET);
  console.log(CYAN + '  ██║  ██║╚██████╔╝███████║███████╗██║ ╚═╝ ██║██║  ██║██║  ██║   ██║   ' + RESET);
  console.log(DIM + '  RSNN-3 // Autonomous Continuous-Learning LQT · RCF · BVT-2 · RWA Runtime' + RESET);
  console.log(bar);
  const st = info.state || {};
  const nv = st.native_voice || {};
  const assim = (info.assimilated_models || []).map((a) => `${a.alias.slice(0, 18)}(${a.layers_assimilated})`).join(', ') || 'none';
  console.log(`  ${DIM}model${RESET}       ${CYAN}${info.model}${RESET}`);
  console.log(`  ${DIM}LQT file${RESET}    ${GREEN}${st.tensors ?? 0} storage entries${RESET} · edit_log ${st.edit_log_entries ?? 0} · verify ${GREEN}${st.verify_edit_log ? 'OK' : 'CHECK'}${RESET} · liquid_params ${st.bayesian_parameters ?? 0}`);
  console.log(`  ${DIM}native RTG${RESET}  ready=${nv.ready ? GREEN + 'YES' + RESET : 'NO'} · steps=${nv.training_steps ?? 0} · breath=${CYAN}${st.breath_phase ?? 'INHALE'}${RESET}`);
  console.log(`  ${DIM}assimilated${RESET} ${assim}`);
  if (info.viz_url) {
    console.log(`  ${DIM}live viz${RESET}    ${GREEN}${BOLD}${info.viz_url}${RESET}  ${DIM}(open in browser while recording)${RESET}`);
  }
  console.log(`  ${DIM}commands${RESET}    /state  /assimilate <path> [N]  /subversion <name> [cap]  /teach <text>  /rollback <N>  /save  /help  /quit`);
  console.log(bar);
  console.log('');
}
