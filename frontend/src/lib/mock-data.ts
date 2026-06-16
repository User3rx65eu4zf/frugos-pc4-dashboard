// Generates realistic-looking historical NASDAQ Composite mock if no JSON is supplied.
export type HistPoint = { date: string; close: number };
export type RealVsPred = { date: string; real: number; predicho: number };

function seeded(seed: number) {
  let s = seed;
  return () => {
    s = (s * 9301 + 49297) % 233280;
    return s / 233280;
  };
}

export function generateHistorical(): HistPoint[] {
  const rnd = seeded(42);
  const start = new Date("2009-01-02");
  const end = new Date("2026-06-12");
  const out: HistPoint[] = [];
  let price = 1500;
  // monthly steps for chart performance
  const cur = new Date(start);
  while (cur <= end) {
    // long-term drift ~ 0.95% / month with volatility, plus a 2020 dip and 2022 dip
    const t = (cur.getTime() - start.getTime()) / (end.getTime() - start.getTime());
    let drift = 0.0095;
    const y = cur.getFullYear();
    const m = cur.getMonth();
    if (y === 2020 && m >= 1 && m <= 3) drift = -0.07;
    if (y === 2022) drift = -0.012;
    if (y === 2026 && m >= 3) drift = -0.008;
    const vol = (rnd() - 0.5) * 0.05;
    price = price * (1 + drift + vol);
    out.push({ date: cur.toISOString().slice(0, 10), close: Math.round(price * 100) / 100 });
    cur.setMonth(cur.getMonth() + 1);
    void t;
  }
  // anchor the last value close to the real last close
  const last = 25888.8398;
  const k = last / out[out.length - 1].close;
  return out.map((p) => ({ ...p, close: Math.round(p.close * k * 100) / 100 }));
}

export function generateRealVsPred(hist: HistPoint[]): RealVsPred[] {
  const tail = hist.slice(-36);
  const rnd = seeded(7);
  return tail.map((p, i) => {
    const noise = (rnd() - 0.5) * p.close * 0.02;
    const lag = i === 0 ? 0 : (p.close - tail[i - 1].close) * 0.4;
    return {
      date: p.date,
      real: p.close,
      predicho: Math.round((p.close + noise - lag) * 100) / 100,
    };
  });
}
