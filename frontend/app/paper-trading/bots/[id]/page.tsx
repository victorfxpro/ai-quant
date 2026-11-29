import { BotLogsTable } from "../../../../components/paper-trading/BotLogsTable";
import { BotStatusBadge } from "../../../../components/paper-trading/BotStatusBadge";
import { ManualClosePositionButton } from "../../../../components/paper-trading/ManualClosePositionButton";
import { OrdersTable } from "../../../../components/paper-trading/OrdersTable";
import { PaperBotControls } from "../../../../components/paper-trading/PaperBotControls";
import { PositionsTable } from "../../../../components/paper-trading/PositionsTable";
import { RiskLimitDisplay } from "../../../../components/paper-trading/RiskLimitDisplay";
import { getPaperBot } from "../../../../lib/api/client";

export default async function PaperBotDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const resolved = await params;
  let bot = null;
  try {
    bot = await getPaperBot(resolved.id);
  } catch {
    bot = null;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Paper bot detail</p>
          <h1 className="text-3xl font-bold">Inspect bot lifecycle and simulated execution</h1>
        </div>
        <BotStatusBadge status={bot?.status ?? "unknown"} />
      </div>
      <PaperBotControls />
      <ManualClosePositionButton />
      <RiskLimitDisplay />
      <div className="grid gap-6 xl:grid-cols-2">
        <OrdersTable />
        <PositionsTable />
      </div>
      <BotLogsTable />
    </div>
  );
}
