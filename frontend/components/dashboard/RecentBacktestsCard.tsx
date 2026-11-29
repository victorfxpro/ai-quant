const backtests = [
  { name: "Trend Follow Daily", status: "completed" },
  { name: "Crypto Momentum", status: "running" },
];

export function RecentBacktestsCard() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h2 className="font-semibold text-white">Recent Backtests</h2>
      <ul className="mt-4 space-y-2 text-sm text-slate-300">
        {backtests.map((backtest) => (
          <li key={backtest.name} className="rounded-lg border border-slate-800 px-3 py-2">
            <div className="font-medium text-slate-100">{backtest.name}</div>
            <div className="mt-1 text-slate-400">Status: {backtest.status}</div>
          </li>
        ))}
      </ul>
    </section>
  );
}
