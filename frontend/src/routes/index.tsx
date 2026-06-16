import { createFileRoute } from "@tanstack/react-router";
import { useMemo } from "react";
import {
  AreaChart,
  Area,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from "recharts";
import { generateRealVsPred } from "@/lib/mock-data";
import { experimentResults, historicalData, predictionData } from "@/lib/project-data";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Proyección NASDAQ Composite con LSTM · Dashboard" },
      {
        name: "description",
        content:
          "Dashboard académico de análisis predictivo del índice NASDAQ Composite (^IXIC) usando un modelo LSTM entrenado con datos post-crisis 2009-2026.",
      },
      { property: "og:title", content: "Proyección NASDAQ Composite con LSTM" },
      {
        property: "og:description",
        content: "Visualización de predicciones LSTM para el índice ^IXIC.",
      },
    ],
  }),
  component: Dashboard,
});

const fmtUSD = (n: number) =>
  n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

function Dashboard() {
  const historical = useMemo(() => historicalData, []);
  const realVsPred = useMemo(() => generateRealVsPred(historical), [historical]);
  const PRED = predictionData;
  const EXPERIMENTS = experimentResults;
  const negative = PRED.variacionPct < 0;

  return (
    <div className="min-h-screen">
      {/* Top bar */}
      <header className="sticky top-0 z-30 glass">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-primary/15 text-primary ring-1 ring-primary/30">
              <svg
                viewBox="0 0 24 24"
                fill="none"
                className="h-5 w-5"
                stroke="currentColor"
                strokeWidth="2"
              >
                <path d="M3 17l6-6 4 4 7-9" />
                <path d="M14 6h6v6" />
              </svg>
            </div>
            <div>
              <p className="font-display text-sm font-semibold tracking-wide">
                NASDAQ · LSTM Forecast
              </p>
              <p className="text-xs text-muted-foreground">
                Proyecto académico de modelado predictivo
              </p>
            </div>
          </div>
          <nav className="hidden gap-6 text-sm text-muted-foreground md:flex">
            <a href="#resumen" className="hover:text-foreground">
              Resumen
            </a>
            <a href="#historico" className="hover:text-foreground">
              Histórico
            </a>
            <a href="#experimentos" className="hover:text-foreground">
              Experimentos
            </a>
            <a href="#modelo" className="hover:text-foreground">
              Modelo
            </a>
            <a href="#arquitectura" className="hover:text-foreground">
              Arquitectura
            </a>
          </nav>
        </div>
      </header>

      {/* Hero */}
      <section className="relative overflow-hidden">
        <div className="absolute inset-0 grid-bg opacity-40" />
        <div className="relative mx-auto max-w-7xl px-6 py-16 md:py-24">
          <span className="inline-flex items-center gap-2 rounded-full border border-primary/30 bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
            <span className="h-1.5 w-1.5 rounded-full bg-primary" />
            ^IXIC · Yahoo Finanzas · LSTM
          </span>
          <h1 className="mt-5 font-display text-4xl font-semibold leading-tight md:text-6xl">
            Proyección del <span className="text-primary">NASDAQ Composite</span>
            <br />
            con redes neuronales LSTM
          </h1>
          <p className="mt-5 max-w-2xl text-base text-muted-foreground md:text-lg">
            Dashboard de análisis predictivo basado en series temporales. Modelo entrenado con datos
            post-crisis (2009–2026), ventana de 30 días y validación experimental sobre distintos
            horizontes históricos.
          </p>
          <div className="mt-6 flex flex-wrap items-center gap-3 text-xs text-muted-foreground">
            <span className="rounded-md border border-border bg-card/60 px-2.5 py-1">
              13,955 registros limpios
            </span>
            <span className="rounded-md border border-border bg-card/60 px-2.5 py-1">
              1971-02-05 → 2026-06-12
            </span>
            <span className="rounded-md border border-border bg-card/60 px-2.5 py-1">
              RMSE {PRED.rmse.toFixed(2)} · MAPE {PRED.mape}%
            </span>
          </div>
        </div>
      </section>

      {/* Summary cards */}
      <section id="resumen" className="mx-auto max-w-7xl px-6 pb-4">
        <div className="grid grid-cols-2 gap-4 md:grid-cols-3 lg:grid-cols-6">
          <MetricCard
            label="Último cierre"
            value={`$${fmtUSD(PRED.ultimoCierre)}`}
            hint={PRED.fechaUltimoCierre}
          />
          <MetricCard
            label="Predicción"
            value={`$${fmtUSD(PRED.prediccion)}`}
            hint="Siguiente cierre"
          />
          <MetricCard
            label="Variación"
            value={`${negative ? "" : "+"}${PRED.variacionPct.toFixed(2)}%`}
            tone={negative ? "danger" : "success"}
          />
          <MetricCard
            label="Tendencia"
            value={PRED.tendencia.toUpperCase()}
            tone={negative ? "danger" : "success"}
          />
          <MetricCard label="RMSE" value={PRED.rmse.toFixed(2)} hint="Error cuadrático" />
          <MetricCard label="MAPE" value={`${PRED.mape}%`} hint="Error relativo" />
        </div>
      </section>

      {/* Charts */}
      <section id="historico" className="mx-auto max-w-7xl px-6 py-10">
        <div className="grid gap-6 lg:grid-cols-3">
          <ChartCard
            title="Histórico ^IXIC"
            subtitle="Cierres anuales reales del NASDAQ Composite (2009 – 2026)"
            className="lg:col-span-2"
          >
            <ResponsiveContainer width="100%" height={320}>
              <AreaChart data={historical} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                <defs>
                  <linearGradient id="g1" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="oklch(0.72 0.16 165)" stopOpacity={0.45} />
                    <stop offset="100%" stopColor="oklch(0.72 0.16 165)" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid stroke="oklch(1 0 0 / 0.06)" vertical={false} />
                <XAxis
                  dataKey="date"
                  stroke="oklch(0.72 0.02 250)"
                  tickFormatter={(d) => d.slice(0, 4)}
                  minTickGap={32}
                  fontSize={11}
                />
                <YAxis
                  stroke="oklch(0.72 0.02 250)"
                  fontSize={11}
                  tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`}
                />
                <Tooltip content={<CustomTooltip />} />
                <Area
                  type="monotone"
                  dataKey="close"
                  stroke="oklch(0.78 0.18 155)"
                  fill="url(#g1)"
                  strokeWidth={2}
                />
              </AreaChart>
            </ResponsiveContainer>
          </ChartCard>

          <ChartCard title="Real vs Predicho" subtitle="Últimos 36 puntos del set de validación">
            <ResponsiveContainer width="100%" height={320}>
              <LineChart data={realVsPred} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                <CartesianGrid stroke="oklch(1 0 0 / 0.06)" vertical={false} />
                <XAxis
                  dataKey="date"
                  stroke="oklch(0.72 0.02 250)"
                  tickFormatter={(d) => d.slice(2, 7)}
                  minTickGap={20}
                  fontSize={11}
                />
                <YAxis
                  stroke="oklch(0.72 0.02 250)"
                  fontSize={11}
                  tickFormatter={(v) => `${(v / 1000).toFixed(0)}k`}
                />
                <Tooltip content={<CustomTooltip />} />
                <Legend wrapperStyle={{ fontSize: 12 }} />
                <Line
                  type="monotone"
                  dataKey="real"
                  stroke="oklch(0.78 0.18 155)"
                  dot={false}
                  strokeWidth={2}
                  name="Real"
                />
                <Line
                  type="monotone"
                  dataKey="predicho"
                  stroke="oklch(0.68 0.15 230)"
                  dot={false}
                  strokeWidth={2}
                  strokeDasharray="4 4"
                  name="Predicho"
                />
              </LineChart>
            </ResponsiveContainer>
          </ChartCard>
        </div>
      </section>

      {/* Experiments table */}
      <section id="experimentos" className="mx-auto max-w-7xl px-6 py-10">
        <SectionHeader
          eyebrow="Comparación experimental"
          title="Selección del modelo productivo"
          desc="Se evaluaron seis configuraciones variando periodo histórico y ventana temporal. El menor error se obtuvo con post-crisis y ventana de 30 días."
        />
        <div className="metric-card mt-6 overflow-hidden p-0">
          <div className="overflow-x-auto">
            <table className="min-w-full text-sm">
              <thead className="bg-muted/40 text-left text-xs uppercase tracking-wider text-muted-foreground">
                <tr>
                  <th className="px-5 py-3 font-medium">#</th>
                  <th className="px-5 py-3 font-medium">Periodo</th>
                  <th className="px-5 py-3 font-medium">Rango</th>
                  <th className="px-5 py-3 font-medium">Ventana</th>
                  <th className="px-5 py-3 font-medium">RMSE</th>
                  <th className="px-5 py-3 font-medium">MAPE</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-border">
                {EXPERIMENTS.map((e, i) => (
                  <tr
                    key={i}
                    className={e.productivo ? "bg-primary/10 text-foreground" : "hover:bg-muted/30"}
                  >
                    <td className="px-5 py-3 font-mono text-muted-foreground">{i + 1}</td>
                    <td className="px-5 py-3">
                      <span className="font-medium">{e.periodo}</span>
                      {e.productivo && (
                        <span className="ml-2 rounded-md bg-primary/20 px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider text-primary">
                          Productivo
                        </span>
                      )}
                    </td>
                    <td className="px-5 py-3 text-muted-foreground">{e.rango}</td>
                    <td className="px-5 py-3 font-mono">{e.ventana}</td>
                    <td className="px-5 py-3 font-mono">{e.rmse.toFixed(4)}</td>
                    <td className="px-5 py-3 font-mono">{e.mape.toFixed(4)}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      {/* Model documentation */}
      <section id="modelo" className="mx-auto max-w-7xl px-6 py-10">
        <SectionHeader
          eyebrow="Modelo LSTM"
          title="Especificación del modelo entrenado"
          desc="Red recurrente de tipo LSTM optimizada para series temporales financieras univariadas."
        />
        <div className="mt-6 grid gap-4 md:grid-cols-3">
          <DocCard
            title="Ventana temporal"
            body="30 días de cierre como contexto para predecir el siguiente cierre. Balance entre captura de tendencia y varianza."
          />
          <DocCard
            title="Periodo de entrenamiento"
            body="Solo datos post-crisis (2009-01-02 → 2026-06-12). Régimen de mercado más estable que el histórico completo desde 1971."
          />
          <DocCard
            title="Sin data leakage"
            body="MinMaxScaler ajustado únicamente con el set de entrenamiento; el set de validación se transforma con los parámetros aprendidos."
          />
          <DocCard
            title="Hiperparámetros"
            body={`Épocas: ${PRED.epocas} · Batch size: ${PRED.batchSize} · Optimizador Adam · Pérdida MSE.`}
          />
          <DocCard
            title="Métricas finales"
            body={`RMSE ${PRED.rmse.toFixed(2)} y MAPE ${PRED.mape}% sobre el set de validación temporal.`}
          />
          <DocCard
            title="Salida"
            body="Predicción del siguiente cierre y exportación a JSON/CSV consumido por este frontend."
          />
        </div>
      </section>

      {/* TO-BE process */}
      <section className="mx-auto max-w-7xl px-6 py-10">
        <SectionHeader
          eyebrow="Proceso TO-BE"
          title="Pipeline de datos y modelado"
          desc="Flujo end-to-end desde la ingesta hasta la visualización."
        />
        <div className="metric-card mt-6 overflow-x-auto">
          <ol className="flex min-w-max items-stretch gap-2">
            {[
              "Descargar datos",
              "Limpiar datos",
              "Normalizar",
              "Crear ventanas",
              "Entrenar LSTM",
              "Evaluar",
              "Predecir",
              "Visualizar",
            ].map((step, i, arr) => (
              <li key={step} className="flex items-center">
                <div className="rounded-lg border border-border bg-muted/40 px-4 py-3 text-sm">
                  <p className="font-mono text-[10px] text-muted-foreground">PASO {i + 1}</p>
                  <p className="mt-1 font-medium">{step}</p>
                </div>
                {i < arr.length - 1 && <span className="px-2 text-primary">→</span>}
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* Architecture */}
      <section id="arquitectura" className="mx-auto max-w-7xl px-6 py-10">
        <SectionHeader
          eyebrow="Arquitectura"
          title="Componentes del sistema"
          desc="Capas desacopladas: ingesta, modelado y visualización."
        />
        <div className="mt-6 grid gap-3 md:grid-cols-5">
          {[
            { t: "Yahoo Finanzas", s: "Fuente ^IXIC" },
            { t: "Procesamiento Python", s: "pandas · numpy" },
            { t: "Modelo LSTM", s: "TensorFlow / Keras" },
            { t: "Resultados", s: "JSON / CSV" },
            { t: "Frontend", s: "React/TanStack en Vercel" },
          ].map((n, i, arr) => (
            <div key={n.t} className="relative">
              <div className="metric-card h-full">
                <p className="font-mono text-[10px] uppercase tracking-wider text-muted-foreground">
                  Capa {i + 1}
                </p>
                <p className="mt-1 font-display text-lg font-semibold">{n.t}</p>
                <p className="mt-1 text-sm text-muted-foreground">{n.s}</p>
              </div>
              {i < arr.length - 1 && (
                <div className="absolute right-[-14px] top-1/2 hidden -translate-y-1/2 text-primary md:block">
                  →
                </div>
              )}
            </div>
          ))}
        </div>
      </section>

      {/* Disclaimer */}
      <section className="mx-auto max-w-7xl px-6 py-10">
        <div className="rounded-2xl border border-warning/30 bg-warning/5 p-6">
          <div className="flex items-start gap-4">
            <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-warning/15 text-warning">
              <svg
                className="h-5 w-5"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2"
              >
                <path d="M12 9v4" />
                <path d="M12 17h.01" />
                <path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0Z" />
              </svg>
            </div>
            <div>
              <h3 className="font-display text-lg font-semibold">Advertencia financiera</h3>
              <p className="mt-2 text-sm text-muted-foreground">
                Las proyecciones generadas son estimaciones basadas en datos históricos. No
                constituyen recomendación financiera, asesoría de inversión ni garantía de
                resultados futuros.
              </p>
            </div>
          </div>
        </div>
      </section>

      <footer className="border-t border-border/60">
        <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-2 px-6 py-8 text-sm text-muted-foreground md:flex-row md:items-center">
          <p>Proyecto académico de modelado predictivo con LSTM.</p>
          <p className="font-mono text-xs">^IXIC · Yahoo Finanzas · {new Date().getFullYear()}</p>
        </div>
      </footer>
    </div>
  );
}

function MetricCard({
  label,
  value,
  hint,
  tone,
}: {
  label: string;
  value: string;
  hint?: string;
  tone?: "success" | "danger";
}) {
  const toneCls =
    tone === "success"
      ? "text-[color:var(--success)]"
      : tone === "danger"
        ? "text-[color:var(--danger)]"
        : "text-foreground";
  return (
    <div className="metric-card">
      <p className="text-[11px] font-medium uppercase tracking-wider text-muted-foreground">
        {label}
      </p>
      <p className={`mt-2 font-display text-2xl font-semibold ${toneCls}`}>{value}</p>
      {hint && <p className="mt-1 text-xs text-muted-foreground">{hint}</p>}
    </div>
  );
}

function ChartCard({
  title,
  subtitle,
  children,
  className = "",
}: {
  title: string;
  subtitle?: string;
  children: React.ReactNode;
  className?: string;
}) {
  return (
    <div className={`metric-card ${className}`}>
      <div className="mb-4 flex items-baseline justify-between">
        <div>
          <h3 className="font-display text-base font-semibold">{title}</h3>
          {subtitle && <p className="text-xs text-muted-foreground">{subtitle}</p>}
        </div>
      </div>
      {children}
    </div>
  );
}

function SectionHeader({ eyebrow, title, desc }: { eyebrow: string; title: string; desc: string }) {
  return (
    <div className="max-w-2xl">
      <p className="font-mono text-xs uppercase tracking-[0.2em] text-primary">{eyebrow}</p>
      <h2 className="mt-2 font-display text-2xl font-semibold md:text-3xl">{title}</h2>
      <p className="mt-2 text-sm text-muted-foreground md:text-base">{desc}</p>
    </div>
  );
}

function DocCard({ title, body }: { title: string; body: string }) {
  return (
    <div className="metric-card">
      <h4 className="font-display text-base font-semibold">{title}</h4>
      <p className="mt-2 text-sm text-muted-foreground">{body}</p>
    </div>
  );
}

function CustomTooltip({
  active,
  payload,
  label,
}: {
  active?: boolean;
  payload?: Array<{ name?: string; value?: number; color?: string; dataKey?: string }>;
  label?: string;
}) {
  if (!active || !payload || !payload.length) return null;
  return (
    <div className="rounded-lg border border-border bg-card/95 px-3 py-2 text-xs shadow-xl backdrop-blur">
      <p className="font-mono text-[10px] uppercase text-muted-foreground">{label}</p>
      {payload.map((p, i) => (
        <p key={i} className="mt-1 flex items-center gap-2 font-mono">
          <span className="h-2 w-2 rounded-full" style={{ background: p.color }} />
          <span className="text-muted-foreground">{p.name || p.dataKey}:</span>
          <span className="font-semibold">
            ${typeof p.value === "number" ? fmtUSD(p.value) : p.value}
          </span>
        </p>
      ))}
    </div>
  );
}
