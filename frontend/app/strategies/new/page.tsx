import { createStrategy, validateStrategy } from "../../../lib/api/client";
import { StrategyBuilder } from "../../../components/strategy-builder/StrategyBuilder";

const initialPayload = {
  schema_version: "1.0.0",
  name: "Trend Follow Daily",
  description: "Simple daily trend following strategy",
  market_universe: {
    market_type: "stock",
    provider: "yfinance",
    symbols: ["AAPL"],
    timeframe: "1d",
  },
  entry_rule_groups: [
    {
      logic: "AND",
      conditions: [],
      groups: [],
    },
  ],
  exit_rule_groups: [
    {
      logic: "AND",
      conditions: [],
      groups: [],
    },
  ],
  indicators: [],
  risk_config: { settings: {} },
  portfolio_config: { max_positions: 1, rebalance: false, allocation_mode: "equal_weight" },
  execution_config: { mode: "backtest", allow_short: false, fees_bps: 0, slippage_bps: 0 },
  metadata: {},
};

export default async function NewStrategyPage() {
  let validationErrors: string[] = [];
  try {
    const validation = await validateStrategy(initialPayload);
    validationErrors = (validation.errors ?? []).map((item) => item.msg ?? "Unknown validation issue");
  } catch {
    validationErrors = ["Backend validation request failed."];
  }

  let strategyId: number | null = null;
  try {
    const created = await createStrategy(initialPayload);
    strategyId = created.id;
  } catch {
    strategyId = null;
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">New strategy</p>
        <h1 className="text-3xl font-bold">Create a no-code strategy</h1>
      </div>
      <StrategyBuilder strategyId={strategyId} payload={initialPayload} validationErrors={validationErrors} />
    </div>
  );
}
