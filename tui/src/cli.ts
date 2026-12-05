import { createInterface } from 'readline';
import { appendFileSync, mkdirSync } from 'fs';
import { resolve, join, dirname } from 'path';
import { fileURLToPath } from 'url';
import { RosemaryBridge } from './bridge.js';
import { renderBanner, type ReadyInfo } from './banner.js';
import { SpinnerLoader } from './loader.js';
import { renderTurnResult, type TurnResultEvent } from './renderer.js';

const __dirname = dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = resolve(__dirname, '../..');

const CYAN = '\x1b[36m';
const GREEN = '\x1b[32m';
const RED = '\x1b[31m';
const DIM = '\x1b[2m';
const BOLD = '\x1b[1m';
const RESET = '\x1b[0m';

function parseArgs() {
  const argv = process.argv.slice(2);
  let modelPath = resolve(REPO_ROOT, 'runtime/runs/rosemary_live_v3/model.lqt');
  let vizPort = 8788;
  let once: string | null = null;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--model' && argv[i + 1]) modelPath = resolve(argv[++i]);
    else if (argv[i] === '--viz-port' && argv[i + 1]) vizPort = Number(argv[++i]);
    else if (argv[i] === '--once' && argv[i + 1]) once = argv[++i];
  }
  return { modelPath, vizPort, once };
}

function logSession(sessionFile: string, entry: Record<string, unknown>): void {
  appendFileSync(sessionFile, JSON.stringify({ ts: new Date().toISOString(), ...entry }) + '\n', 'utf-8');
}

async function main() {
  const args = parseArgs();
  const sessionsDir = resolve(__dirname, '../.sessions');
  mkdirSync(sessionsDir, { recursive: true });
  const sessionFile = join(sessionsDir, `session_${Date.now()}.jsonl`);

  const loader = new SpinnerLoader();
  loader.start('Booting native C++ LQT + RCF + BVT-2 + Sovereignty runtime');
  const bridge = new RosemaryBridge({ modelPath: args.modelPath, vizPort: args.vizPort });

  let ready: ReadyInfo;
  try {
    ready = await bridge.waitForReady();
  } catch (err: any) {
    loader.stop();
    console.error(`${RED}Failed to boot Rosemary runtime:${RESET} ${err.message}`);
    process.exit(1);
  }
  loader.stop();
  renderBanner(ready);

  const handleTurn = async (text: string) => {
    loader.start('Computing RCF · BVT-2 · SECT · IALA · LQT/RWA');
    try {
      const ev = (await bridge.send({ cmd: 'turn', text })) as TurnResultEvent;
      loader.stop();
      renderTurnResult(ev);
      logSession(sessionFile, { role: 'turn', text, reply: ev.reply, lqt: ev.lqt, triaxial: ev.triaxial });
    } catch (err: any) {
      loader.stop();
      console.error(`${RED}Turn error:${RESET} ${err.message}\n`);
    }
  };

  if (args.once) {
    await handleTurn(args.once);
    await bridge.shutdown();
    return;
  }

  const rl = createInterface({
    input: process.stdin,
    output: process.stdout,
    prompt: `${BOLD}${CYAN}you ›${RESET} `,
  });

  rl.prompt();
  rl.on('line', async (raw) => {
    const line = raw.trim();
    if (!line) {
      rl.prompt();
      return;
    }
    if (line.startsWith('/')) {
      const parts = line.split(/\s+/);
      const cmd = parts[0].toLowerCase();
      try {
        if (cmd === '/quit' || cmd === '/exit') {
          rl.close();
          return;
        } else if (cmd === '/help') {
          console.log(`${DIM}Commands: /state | /assimilate <path> [layers] | /subversion <name> [cap] | /teach <text> | /rollback <N> | /save | /viz | /quit${RESET}\n`);
        } else if (cmd === '/viz') {
          console.log(`${GREEN}Live Viz URL:${RESET} ${ready.viz_url || 'not started'}\n`);
        } else if (cmd === '/state') {
          const res = await bridge.send({ cmd: 'state' });
          console.log(JSON.stringify(res.state, null, 2) + '\n');
        } else if (cmd === '/save') {
          const res = await bridge.send({ cmd: 'save' });
          console.log(`${GREEN}Saved model.lqt:${RESET} ${JSON.stringify(res.info)}\n`);
        } else if (cmd === '/teach') {
          const target = line.slice('/teach'.length).trim();
          if (!target) console.log('usage: /teach <utterance>\n');
          else {
            loader.start('Training native byte-voice (RTG) on current cognitive state');
            const res = await bridge.send({ cmd: 'teach', target, repeats: 4 });
            loader.stop();
            console.log(`${GREEN}Voice grounded:${RESET} ${JSON.stringify(res.result)}\n`);
          }
        } else if (cmd === '/assimilate') {
          if (parts.length < 2) console.log('usage: /assimilate <model_path> [max_layers]\n');
          else {
            loader.start(`Assimilating ${parts[1]} into RWA {B, Φ, R, T, ε}`);
            const res = await bridge.send({ cmd: 'assimilate', path: parts[1], max_layers: Number(parts[2] || 8) });
            loader.stop();
            console.log(`${GREEN}Assimilated into RWA:${RESET} ${JSON.stringify(res.entry, null, 2)}\n`);
          }
        } else if (cmd === '/subversion') {
          if (parts.length < 2) console.log('usage: /subversion <name> [capability]\n');
          else {
            loader.start(`Synthesizing standalone sub-version ${parts[1]}.lqt`);
            const res = await bridge.send({ cmd: 'subversion', name: parts[1], capability: parts[2] || null });
            loader.stop();
            console.log(`${GREEN}Sub-version deployed:${RESET} ${JSON.stringify(res.manifest, null, 2)}\n`);
          }
        } else if (cmd === '/rollback') {
          const n = Number(parts[1] || 1);
          const res = await bridge.send({ cmd: 'rollback', n });
          console.log(`${GREEN}Rolled back:${RESET} ${JSON.stringify(res.result)}\n`);
        } else {
          console.log(`${RED}Unknown command:${RESET} ${cmd} (try /help)\n`);
        }
      } catch (err: any) {
        loader.stop();
        console.error(`${RED}Command failed:${RESET} ${err.message}\n`);
      }
      rl.prompt();
      return;
    }

    rl.pause();
    await handleTurn(line);
    rl.resume();
    rl.prompt();
  });

  rl.on('close', async () => {
    console.log(`\n${DIM}Saving continuous LQT state & edit log...${RESET}`);
    await bridge.shutdown();
    console.log(`${GREEN}Session saved (${sessionFile}).${RESET}`);
    process.exit(0);
  });
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
