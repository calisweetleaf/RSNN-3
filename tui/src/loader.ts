const FRAMES = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏'];
const CYAN = '\x1b[36m';
const DIM = '\x1b[2m';
const RESET = '\x1b[0m';

export class SpinnerLoader {
  private timer: NodeJS.Timeout | null = null;
  private idx = 0;
  private startedAt = 0;
  private label = 'Thinking';

  start(label = 'Computing RCF · BVT-2 · LQT · RWA'): void {
    this.stop();
    this.label = label;
    this.startedAt = Date.now();
    this.idx = 0;
    if (!process.stdout.isTTY) return;
    this.render();
    this.timer = setInterval(() => this.render(), 80);
  }

  private render(): void {
    const frame = FRAMES[this.idx++ % FRAMES.length];
    const secs = ((Date.now() - this.startedAt) / 1000).toFixed(1);
    process.stdout.write(`\r\x1b[K  ${CYAN}${frame}${RESET} ${DIM}${this.label} (${secs}s)${RESET}`);
  }

  stop(): void {
    if (this.timer) {
      clearInterval(this.timer);
      this.timer = null;
    }
    if (process.stdout.isTTY) {
      process.stdout.write('\r\x1b[K');
    }
  }
}
