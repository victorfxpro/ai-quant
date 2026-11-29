export function TopStatusBar() {
  return (
    <div className="flex items-center justify-between border-b border-slate-800 bg-slate-950/80 px-6 py-3 text-sm text-slate-300">
      <span>Single-user local-first MVP</span>
      <span className="rounded-full bg-emerald-500/10 px-3 py-1 text-emerald-300">Simulation only</span>
    </div>
  );
}
