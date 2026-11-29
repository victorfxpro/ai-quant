import { ManualClosePositionButton } from "../../components/paper-trading/ManualClosePositionButton";
import { PositionsTable } from "../../components/paper-trading/PositionsTable";
import { listPaperPositions } from "../../lib/api/client";

export default async function PositionsPage() {
  let positions = [];
  try {
    positions = await listPaperPositions();
  } catch {
    positions = [];
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Positions</p>
        <h1 className="text-3xl font-bold">Review simulated open and closed positions</h1>
      </div>
      <ManualClosePositionButton />
      <PositionsTable positions={positions} />
    </div>
  );
}
