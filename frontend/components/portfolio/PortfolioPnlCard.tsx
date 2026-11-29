type PortfolioPnlCardProps = {
  realizedPnl?: string;
  unrealizedPnl?: string;
  portfolioEquity?: string;
};

export function PortfolioPnlCard({ realizedPnl = "+$240", unrealizedPnl = "+$80", portfolioEquity = "$10,320" }: PortfolioPnlCardProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h2 className="font-semibold text-white">Simulated PnL</h2>
      <dl className="mt-4 grid gap-3 text-sm text-slate-300 md:grid-cols-3">
        <div>
          <dt className="text-slate-400">Realized PnL</dt>
          <dd className="mt-1 font-medium text-emerald-300">{realizedPnl}</dd>
        </div>
        <div>
          <dt className="text-slate-400">Unrealized PnL</dt>
          <dd className="mt-1 font-medium text-emerald-300">{unrealizedPnl}</dd>
        </div>
        <div>
          <dt className="text-slate-400">Portfolio Equity</dt>
          <dd className="mt-1 font-medium text-white">{portfolioEquity}</dd>
        </div>
      </dl>
    </section>
  );
}
