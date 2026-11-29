import { RiskDisclaimer } from "../../components/disclaimers/RiskDisclaimer";
import { OptimizationResultsTable } from "../../components/optimization/OptimizationResultsTable";
import { OverfittingWarning } from "../../components/optimization/OverfittingWarning";
import { ParameterRangeEditor } from "../../components/optimization/ParameterRangeEditor";
import { runOptimization } from "../../lib/api/client";

const requestPayload = {
  strategy_version_id: 1,
  search_type: "grid",
  ranking_metric: "total_return",
  parameter_ranges: [{ path: "indicators[0].params.length", kind: "int", values: [10, 20, 30] }],
};

export default async function OptimizationPage() {
  let run = null;
  try {
    run = await runOptimization(requestPayload);
  } catch {
    run = null;
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Optimization</p>
        <h1 className="text-3xl font-bold">Explore parameter search results</h1>
      </div>
      <RiskDisclaimer />
      <ParameterRangeEditor ranges={run?.parameter_space as Array<{ path: string; values: Array<string | number | boolean> }> | undefined} />
      <OverfittingWarning />
      <OptimizationResultsTable results={run?.results} />
    </div>
  );
}
