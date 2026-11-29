export function PaperBotControls() {
  return (
    <div className="flex flex-wrap gap-3">
      <button className="rounded-lg bg-emerald-500 px-4 py-2 text-sm font-medium text-slate-950">Start</button>
      <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200">Pause</button>
      <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200">Resume</button>
      <button className="rounded-lg border border-rose-700 px-4 py-2 text-sm text-rose-200">Stop</button>
    </div>
  );
}
