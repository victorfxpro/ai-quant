import { OptimizationResultsTable } from "../../../components/optimization/OptimizationResultsTable";
import { OverfittingWarning } from "../../../components/optimization/OverfittingWarning";
import { getOptimization } from "../../../lib/api/client";

export default async function OptimizationDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const resolved = await params;
  let optimization = null;
  try {
    optimization = await getOptimization(resolved.id);
  } catch {
    optimization = null;
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Optimization detail</p>
        <h1 className="text-3xl font-bold">Inspect ranked optimization candidates</h1>
      </div>
      <OverfittingWarning />
      <OptimizationResultsTable results={optimization?.results} />
    </div>
  );
}
