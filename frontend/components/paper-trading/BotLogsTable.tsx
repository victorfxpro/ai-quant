type BotLogsTableProps = {
  logs?: Array<Record<string, unknown>>;
};

const defaultLogs = [
  { created_at: "2026-01-01 09:30", message: "Bot started" },
  { created_at: "2026-01-01 09:31", message: "Signal evaluated" },
];

export function BotLogsTable({ logs = defaultLogs }: BotLogsTableProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Bot Logs</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Timestamp</th>
            <th className="pb-2">Message</th>
          </tr>
        </thead>
        <tbody>
          {logs.map((log, index) => (
            <tr key={`${log.created_at ?? index}-${log.message ?? "log"}`} className="border-t border-slate-800">
              <td className="py-2">{String(log.created_at ?? log.timestamp ?? "n/a")}</td>
              <td className="py-2">{String(log.message ?? "n/a")}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
