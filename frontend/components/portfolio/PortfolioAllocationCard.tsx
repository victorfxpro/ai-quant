type PortfolioAllocationCardProps = {
  allocationByAsset?: Record<string, number>;
  allocationByMarket?: Record<string, number>;
};

const defaultByAsset = { AAPL: 45, "BTC/USDT": 35, Cash: 20 };
const defaultByMarket = { Stocks: 45, Crypto: 35, Cash: 20 };

export function PortfolioAllocationCard({ allocationByAsset = defaultByAsset, allocationByMarket = defaultByMarket }: PortfolioAllocationCardProps) {
  return (
    <section className="grid gap-6 xl:grid-cols-2">
      <article className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
        <h2 className="font-semibold text-white">Allocation by Asset</h2>
        <ul className="mt-4 space-y-2 text-sm text-slate-300">
          {Object.entries(allocationByAsset).map(([label, value]) => (
            <li key={label} className="flex items-center justify-between rounded-lg border border-slate-800 px-3 py-2">
              <span>{label}</span>
              <span>{value}</span>
            </li>
          ))}
        </ul>
      </article>
      <article className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
        <h2 className="font-semibold text-white">Allocation by Market</h2>
        <ul className="mt-4 space-y-2 text-sm text-slate-300">
          {Object.entries(allocationByMarket).map(([label, value]) => (
            <li key={label} className="flex items-center justify-between rounded-lg border border-slate-800 px-3 py-2">
              <span>{label}</span>
              <span>{value}</span>
            </li>
          ))}
        </ul>
      </article>
    </section>
  );
}
