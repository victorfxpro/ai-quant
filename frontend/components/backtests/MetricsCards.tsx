type MetricsCardsProps = {
  metrics?: Array<{ label: string; value: string }>;
};

const defaultMetrics = [
  { label: "Total Return", value: "+12.4%" },
  { label: "Sharpe Ratio", value: "1.48" },
  { label: "Max Drawdown", value: "6.2%" },
  { label: "Trades", value: "18" },
];

export function MetricsCards({ metrics = defaultMetrics }: MetricsCardsProps) {
  return (
    <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
      {metrics.map((metric) => (
        <article key={metric.label} className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
          <p className="text-xs uppercase tracking-wide text-slate-400">{metric.label}</p>
          <p className="mt-3 text-2xl font-semibold text-white">{metric.value}</p>
        </article>
      ))}
    </section>
  );
}
