export function EmptyState({ message }: { message: string }) {
  return <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 text-sm text-slate-400">{message}</div>;
}
