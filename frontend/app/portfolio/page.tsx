import { RiskDisclaimer } from "../../components/disclaimers/RiskDisclaimer";
import { PortfolioAllocationCard } from "../../components/portfolio/PortfolioAllocationCard";
import { PortfolioPnlCard } from "../../components/portfolio/PortfolioPnlCard";
import { getPortfolioState } from "../../lib/api/client";

export default async function PortfolioPage() {
  let portfolio = null;
  try {
    portfolio = await getPortfolioState();
  } catch {
    portfolio = null;
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Portfolio</p>
        <h1 className="text-3xl font-bold">Review simulated portfolio allocations and PnL</h1>
      </div>
      <RiskDisclaimer />
      <PortfolioPnlCard
        realizedPnl={portfolio ? `$${portfolio.total_equity - portfolio.total_cash}` : undefined}
        unrealizedPnl={portfolio ? `$${portfolio.total_equity - portfolio.total_cash}` : undefined}
        portfolioEquity={portfolio ? `$${portfolio.total_equity}` : undefined}
      />
      <PortfolioAllocationCard
        allocationByAsset={portfolio?.allocation_by_asset}
        allocationByMarket={portfolio?.allocation_by_market}
      />
    </div>
  );
}
