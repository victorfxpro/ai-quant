import { ConditionBuilder } from "./ConditionBuilder";

export function RuleGroupBuilder() {
  return (
    <section className="space-y-4 rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <div>
        <h3 className="font-semibold text-white">Rule Group Builder</h3>
        <p className="mt-2 text-sm text-slate-400">Compose nested AND/OR logic groups for strategy entry and exit conditions.</p>
      </div>
      <ConditionBuilder />
      <ConditionBuilder summary="Add additional conditions or nested rule groups to refine the signal." />
    </section>
  );
}
