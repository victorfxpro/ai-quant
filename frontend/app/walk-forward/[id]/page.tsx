import { OverfittingWarning } from "../../../components/walk-forward/OverfittingWarning";
import { TrainTestSegmentChart } from "../../../components/walk-forward/TrainTestSegmentChart";
import { WalkForwardResultsView } from "../../../components/walk-forward/WalkForwardResultsView";
import { getWalkForward } from "../../../lib/api/client";

export default async function WalkForwardDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const resolved = await params;
  let run = null;
  try {
    run = await getWalkForward(resolved.id);
  } catch {
    run = null;
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Walk-forward detail</p>
        <h1 className="text-3xl font-bold">Inspect rolling train/test segments</h1>
      </div>
      <OverfittingWarning />
      <TrainTestSegmentChart segments={run?.segment_results} />
      <WalkForwardResultsView rows={run?.segment_results} />
    </div>
  );
}
