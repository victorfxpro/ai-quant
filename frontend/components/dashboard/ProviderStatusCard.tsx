const providers = [
  { name: "mock", status: "healthy" },
  { name: "yfinance", status: "healthy" },
  { name: "ccxt", status: "healthy" },
];

export function ProviderStatusCard() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h2 className="font-semibold text-white">Provider Status</h2>
      <ul className="mt-4 space-y-2 text-sm text-slate-300">
        {providers.map((provider) => (
          <li key={provider.name} className="flex items-center justify-between rounded-lg border border-slate-800 px-3 py-2">
            <span>{provider.name}</span>
            <span className="text-emerald-300">{provider.status}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}
