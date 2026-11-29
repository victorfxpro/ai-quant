import { RiskDisclaimer } from "../../components/disclaimers/RiskDisclaimer";
import { OverfittingWarning } from "../../components/walk-forward/OverfittingWarning";
import { TrainTestSegmentChart } from "../../components/walk-forward/TrainTestSegmentChart";
import { WalkForwardResultsView } from "../../components/walk-forward/WalkForwardResultsView";
import { runWalkForward } from "../../lib/api/client";

const requestPayload = {
  strategy_version_id: 1,
  ranking_metric: "total_return",
  train_window: 20,
  test_window: 10,
  step: 10,
};

export default async function WalkForwardPage() {
  let run = null;
  try {
    run = await runWalkForward(requestPayload);
  } catch {
    run = null;
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Walk-forward analysis</p>
        <h1 className="text-3xl font-bold">Compare train and test performance windows</h1>
      </div>
      <RiskDisclaimer />
      <OverfittingWarning />
      <TrainTestSegmentChart segments={run?.segment_results} />
      <WalkForwardResultsView rows={run?.segment_results} />
    </div>
  );
}
