const limits = [
  "Max daily loss: 5%",
  "Max drawdown kill switch: 10%",
  "Max open positions: 5",
];

export function RiskLimitDisplay() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Risk Limits</h3>
      <ul className="mt-3 list-disc space-y-2 pl-5 text-sm text-slate-300">
        {limits.map((limit) => (
          <li key={limit}>{limit}</li>
        ))}
      </ul>
    </section>
  );
}
