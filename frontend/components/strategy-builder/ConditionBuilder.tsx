type ConditionBuilderProps = {
  summary?: string;
};

export function ConditionBuilder({ summary = "Configure comparison operands and operators." }: ConditionBuilderProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4 text-sm text-slate-300">
      <h3 className="font-semibold text-white">Condition Builder</h3>
      <p className="mt-2">{summary}</p>
    </section>
  );
}
