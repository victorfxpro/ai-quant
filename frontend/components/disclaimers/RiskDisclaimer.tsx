const defaultItems = [
  "This is not financial advice.",
  "Backtests do not guarantee future performance.",
  "Paper trading does not guarantee live trading results.",
  "The MVP does not execute real trades.",
  "Users are responsible for all trading decisions.",
];

export function RiskDisclaimer({ items = defaultItems }: { items?: string[] }) {
  return (
    <section className="rounded-2xl border border-amber-700/40 bg-amber-950/30 p-4 text-sm text-amber-100">
      <h2 className="mb-2 font-semibold uppercase tracking-wide text-amber-300">Risk Disclaimer</h2>
      <ul className="list-disc space-y-1 pl-5">
        {items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </section>
  );
}
