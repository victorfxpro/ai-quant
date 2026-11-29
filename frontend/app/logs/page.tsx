import { BotLogsTable } from "../../components/paper-trading/BotLogsTable";
import { listBotLogs } from "../../lib/api/client";

export default async function LogsPage() {
  let logs = [];
  try {
    logs = await listBotLogs();
  } catch {
    logs = [];
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Logs</p>
        <h1 className="text-3xl font-bold">Inspect bot decision logs</h1>
      </div>
      <BotLogsTable logs={logs} />
    </div>
  );
}
