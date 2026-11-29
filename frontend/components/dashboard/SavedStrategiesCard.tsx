const strategies = ["Trend Follow Daily", "Crypto Momentum", "Mean Reversion FX"];

export function SavedStrategiesCard() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h2 className="font-semibold text-white">Saved Strategies</h2>
      <ul className="mt-4 space-y-2 text-sm text-slate-300">
        {strategies.map((strategy) => (
          <li key={strategy} className="rounded-lg border border-slate-800 px-3 py-2">{strategy}</li>
        ))}
      </ul>
    </section>
  );
}
