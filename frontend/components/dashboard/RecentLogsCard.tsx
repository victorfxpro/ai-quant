const logs = [
  "Bot started and waiting for next evaluation window.",
  "Backtest completed with updated summary metrics.",
];

export function RecentLogsCard() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h2 className="font-semibold text-white">Recent Logs</h2>
      <ul className="mt-4 space-y-2 text-sm text-slate-300">
        {logs.map((log) => (
          <li key={log} className="rounded-lg border border-slate-800 px-3 py-2">{log}</li>
        ))}
      </ul>
    </section>
  );
}
