export function ErrorState({ message }: { message: string }) {
  return <div className="rounded-xl border border-rose-900 bg-rose-950/40 p-4 text-sm text-rose-200">{message}</div>;
}
