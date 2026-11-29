type ParameterRangeEditorProps = {
  ranges?: Array<{ path: string; values: Array<string | number | boolean> }>;
};

const defaultRanges = [
  { path: "indicators[0].params.length", values: [10, 20, 30] },
  { path: "risk_config.settings.max_daily_loss", values: [3, 5, 7] },
];

export function ParameterRangeEditor({ ranges = defaultRanges }: ParameterRangeEditorProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Parameter Range Editor</h3>
      <div className="mt-4 space-y-3 text-sm text-slate-300">
        {ranges.map((item) => (
          <div key={item.path} className="rounded-xl border border-slate-800 px-4 py-3">
            <div className="font-medium text-slate-100">{item.path}</div>
            <div className="mt-1 text-slate-400">Values: {item.values.join(", ")}</div>
          </div>
        ))}
      </div>
    </section>
  );
}
