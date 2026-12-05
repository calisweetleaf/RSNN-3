import { spawn, type ChildProcessWithoutNullStreams } from 'child_process';
import { createInterface } from 'readline';
import { EventEmitter } from 'events';
import { resolve, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = resolve(__dirname, '../..');

export interface BridgeOptions {
  modelPath: string;
  vizPort: number;
  pythonBin?: string;
}

export class RosemaryBridge extends EventEmitter {
  private proc: ChildProcessWithoutNullStreams;
  private pending: Array<{ resolve: (v: any) => void; reject: (e: Error) => void }> = [];
  private closed = false;

  constructor(opts: BridgeOptions) {
    super();
    const py = opts.pythonBin || 'python3';
    this.proc = spawn(
      py,
      ['-u', '-m', 'runtime.tui_bridge', '--model', opts.modelPath, '--viz-port', String(opts.vizPort)],
      {
        cwd: REPO_ROOT,
        env: { ...process.env, BIOC_STORAGE_PATH: process.env.BIOC_STORAGE_PATH || '/tmp/rsnn3_bioc' },
        stdio: ['pipe', 'pipe', 'pipe'],
      },
    );

    const rl = createInterface({ input: this.proc.stdout });
    rl.on('line', (line) => {
      const trimmed = line.trim();
      if (!trimmed) return;
      try {
        const msg = JSON.parse(trimmed);
        if (msg.type === 'ready') {
          this.emit('ready', msg);
        } else if (this.pending.length > 0) {
          const next = this.pending.shift()!;
          if (msg.type === 'error') next.reject(new Error(msg.error || 'runtime error'));
          else next.resolve(msg);
        } else {
          this.emit('event', msg);
        }
      } catch {
        // ignore non-json noise
      }
    });

    this.proc.on('exit', (code) => {
      this.closed = true;
      while (this.pending.length > 0) {
        this.pending.shift()!.reject(new Error(`Rosemary runtime exited (code ${code})`));
      }
      this.emit('exit', code);
    });
  }

  waitForReady(): Promise<any> {
    return new Promise((resolveReady, rejectReady) => {
      this.once('ready', resolveReady);
      this.once('exit', (code) => rejectReady(new Error(`Runtime exited before ready (code ${code})`)));
    });
  }

  send(payload: Record<string, unknown>): Promise<any> {
    if (this.closed) return Promise.reject(new Error('Rosemary runtime is closed'));
    return new Promise((res, rej) => {
      this.pending.push({ resolve: res, reject: rej });
      this.proc.stdin.write(JSON.stringify(payload) + '\n');
    });
  }

  async shutdown(): Promise<void> {
    if (this.closed) return;
    try {
      await this.send({ cmd: 'quit' });
    } catch {
      this.proc.kill('SIGTERM');
    }
  }
}
