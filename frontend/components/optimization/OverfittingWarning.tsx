export function OverfittingWarning() {
  return (
    <section className="rounded-2xl border border-amber-700/40 bg-amber-950/30 p-4 text-sm text-amber-100">
      <h3 className="font-semibold uppercase tracking-wide text-amber-300">Overfitting Warning</h3>
      <p className="mt-2">Optimization results must be compared against out-of-sample performance before they are trusted.</p>
    </section>
  );
}
