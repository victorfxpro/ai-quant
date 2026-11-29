const signals = [
  { timestamp: "2026-01-01", entry: "Yes", exit: "No" },
  { timestamp: "2026-01-02", entry: "No", exit: "Yes" },
];

export function SignalTable() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Signals</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Timestamp</th>
            <th className="pb-2">Entry</th>
            <th className="pb-2">Exit</th>
          </tr>
        </thead>
        <tbody>
          {signals.map((signal) => (
            <tr key={`${signal.timestamp}-${signal.entry}-${signal.exit}`} className="border-t border-slate-800">
              <td className="py-2">{signal.timestamp}</td>
              <td className="py-2">{signal.entry}</td>
              <td className="py-2">{signal.exit}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
