export function BotStatusBadge({ status = "running" }: { status?: string }) {
  const tone = status === "running" ? "border-emerald-700 text-emerald-200" : status === "paused" ? "border-amber-700 text-amber-200" : "border-slate-700 text-slate-200";
  return <span className={`rounded-full px-3 py-1 text-xs ${tone}`}>{status}</span>;
}
