import { RiskDisclaimer } from "../../../components/disclaimers/RiskDisclaimer";
import { BacktestRunForm } from "../../../components/backtests/BacktestRunForm";
import { runBacktest } from "../../../lib/api/client";

const requestPayload = {
  strategy_version_id: 1,
  provider_name: "mock",
  symbol: "MOCK-USD",
  timeframe: "1d",
  initial_capital: 10000,
};

export default async function NewBacktestPage() {
  let run = null;
  try {
    run = await runBacktest(requestPayload);
  } catch {
    run = null;
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">New backtest</p>
        <h1 className="text-3xl font-bold">Run a simulation-only backtest</h1>
      </div>
      <RiskDisclaimer />
      <BacktestRunForm
        status={run?.status ?? "ready"}
        finalEquity={run?.summary_metrics?.final_equity ? `$${run.summary_metrics.final_equity}` : "$10,000"}
      />
    </div>
  );
}
