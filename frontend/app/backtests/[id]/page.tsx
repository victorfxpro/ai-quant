import { BenchmarkComparisonView } from "../../../components/backtests/BenchmarkComparisonView";
import { DrawdownChart } from "../../../components/backtests/DrawdownChart";
import { EquityCurveChart } from "../../../components/backtests/EquityCurveChart";
import { MetricsCards } from "../../../components/backtests/MetricsCards";
import { MonthlyReturnsTable } from "../../../components/backtests/MonthlyReturnsTable";
import { OrdersTable } from "../../../components/backtests/OrdersTable";
import { SignalTable } from "../../../components/backtests/SignalTable";
import { TradeTable } from "../../../components/backtests/TradeTable";
import { RiskDisclaimer } from "../../../components/disclaimers/RiskDisclaimer";
import { getBacktest } from "../../../lib/api/client";

export default async function BacktestDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const resolved = await params;
  let backtest = null;
  try {
    backtest = await getBacktest(resolved.id);
  } catch {
    backtest = null;
  }

  const metrics = backtest?.summary_metrics
    ? Object.entries(backtest.summary_metrics)
        .slice(0, 4)
        .map(([label, value]) => ({ label, value: String(value) }))
    : undefined;

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Backtest result</p>
        <h1 className="text-3xl font-bold">Inspect simulation metrics and history</h1>
      </div>
      <RiskDisclaimer />
      <MetricsCards metrics={metrics} />
      <div className="grid gap-6 xl:grid-cols-2">
        <EquityCurveChart />
        <DrawdownChart />
      </div>
      <MonthlyReturnsTable />
      <BenchmarkComparisonView />
      <TradeTable />
      <OrdersTable />
      <SignalTable />
    </div>
  );
}
