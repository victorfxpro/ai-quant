type StrategyJsonViewerProps = {
  payload: object;
};

export function StrategyJsonViewer({ payload }: StrategyJsonViewerProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
      <h3 className="font-semibold text-white">Strategy JSON</h3>
      <pre className="mt-3 overflow-auto rounded-xl bg-slate-950 p-4 text-xs text-slate-300">
        {JSON.stringify(payload, null, 2)}
      </pre>
    </section>
  );
}
