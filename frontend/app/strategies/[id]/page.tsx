import { getStrategy, validateStrategy } from "../../../lib/api/client";
import { StrategyBuilder } from "../../../components/strategy-builder/StrategyBuilder";

export default async function StrategyDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const resolved = await params;

  let strategy = null;
  let validationErrors: string[] = [];
  try {
    strategy = await getStrategy(resolved.id);
    const validation = await validateStrategy(strategy.strategy);
    validationErrors = (validation.errors ?? []).map((item) => item.msg ?? "Unknown validation issue");
  } catch {
    strategy = null;
    validationErrors = ["Backend strategy detail request failed."];
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Strategy detail</p>
        <h1 className="text-3xl font-bold">Review and edit local strategy details</h1>
      </div>
      <StrategyBuilder
        strategyId={strategy?.id ?? null}
        payload={strategy?.strategy ?? {}}
        validationErrors={validationErrors}
      />
    </div>
  );
}
