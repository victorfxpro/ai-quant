const bots = [
  { name: "Trend Follow Bot", status: "running" },
  { name: "Crypto Momentum Bot", status: "paused" },
];

export function ActivePaperBotsCard() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h2 className="font-semibold text-white">Active Paper Bots</h2>
      <ul className="mt-4 space-y-2 text-sm text-slate-300">
        {bots.map((bot) => (
          <li key={bot.name} className="rounded-lg border border-slate-800 px-3 py-2">
            <div className="font-medium text-slate-100">{bot.name}</div>
            <div className="mt-1 text-slate-400">Status: {bot.status}</div>
          </li>
        ))}
      </ul>
    </section>
  );
}
