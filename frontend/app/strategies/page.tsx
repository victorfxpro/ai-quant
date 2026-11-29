import Link from "next/link";

import { listStrategies } from "../../lib/api/client";

export default async function StrategiesPage() {
  let strategies = [];
  try {
    strategies = await listStrategies();
  } catch {
    strategies = [];
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Strategies</p>
          <h1 className="text-3xl font-bold">Manage local strategy definitions</h1>
        </div>
        <Link href="/strategies/new" className="rounded-lg bg-cyan-500 px-4 py-2 text-sm font-medium text-slate-950">
          New Strategy
        </Link>
      </div>
      <div className="grid gap-4">
        {strategies.length ? (
          strategies.map((strategy) => (
            <Link key={strategy.id} href={`/strategies/${strategy.id}`} className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
              <div className="flex items-center justify-between gap-3">
                <div>
                  <h2 className="text-lg font-semibold">{strategy.name}</h2>
                  <p className="mt-2 text-sm text-slate-400">Schema: {strategy.schema_version}</p>
                </div>
                <span className="rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-200">{strategy.status}</span>
              </div>
            </Link>
          ))
        ) : (
          <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5 text-sm text-slate-400">
            No saved strategies returned by the backend yet.
          </div>
        )}
      </div>
    </div>
  );
}
