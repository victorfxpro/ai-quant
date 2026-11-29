type StrategyActionsProps = {
  strategyId?: number | null;
  importReady?: boolean;
  exportReady?: boolean;
};

export function StrategyActions({ strategyId = null, importReady = true, exportReady = true }: StrategyActionsProps) {
  return (
    <div className="flex flex-wrap gap-3">
      <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200" disabled={strategyId == null}>
        Duplicate
      </button>
      <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200" disabled={!importReady}>
        Import
      </button>
      <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200" disabled={!exportReady || strategyId == null}>
        Export
      </button>
    </div>
  );
}
