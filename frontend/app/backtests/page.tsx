import Link from "next/link";

import { listBacktests } from "../../lib/api/client";

export default async function BacktestsPage() {
  let backtests = [];
  try {
    backtests = await listBacktests();
  } catch {
    backtests = [];
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Backtests</p>
          <h1 className="text-3xl font-bold">Review local simulation runs</h1>
        </div>
        <Link href="/backtests/new" className="rounded-lg bg-cyan-500 px-4 py-2 text-sm font-medium text-slate-950">
          New Backtest
        </Link>
      </div>
      <div className="grid gap-4">
        {backtests.length ? (
          backtests.map((item) => (
            <Link key={item.id} href={`/backtests/${item.id}`} className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-lg font-semibold">Run #{item.id}</h2>
                  <p className="mt-2 text-sm text-slate-400">Provider: {item.provider_name}</p>
                </div>
                <span className="rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-200">{item.status}</span>
              </div>
            </Link>
          ))
        ) : (
          <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5 text-sm text-slate-400">
            No backtests have been returned by the backend yet.
          </div>
        )}
      </div>
    </div>
  );
}
