import { ExecutionConfigForm } from "./ExecutionConfigForm";
import { IndicatorSelector } from "./IndicatorSelector";
import { PortfolioConfigForm } from "./PortfolioConfigForm";
import { RiskConfigForm } from "./RiskConfigForm";
import { RuleGroupBuilder } from "./RuleGroupBuilder";
import { StrategyActions } from "./StrategyActions";
import { StrategyJsonViewer } from "./StrategyJsonViewer";
import { ValidationErrors } from "./ValidationErrors";

type StrategyBuilderProps = {
  strategyId?: number | null;
  payload?: Record<string, unknown>;
  validationErrors?: string[];
};

const samplePayload = {
  schema_version: "1.0.0",
  name: "Trend Follow Daily",
  market_universe: {
    market_type: "stock",
    provider: "yfinance",
    symbols: ["AAPL"],
    timeframe: "1d",
  },
};

export function StrategyBuilder({ strategyId = null, payload = samplePayload, validationErrors = [] }: StrategyBuilderProps) {
  return (
    <div className="space-y-6">
      <StrategyActions strategyId={strategyId} />
      <div className="grid gap-6 xl:grid-cols-[2fr_1fr]">
        <div className="space-y-6">
          <RuleGroupBuilder />
          <IndicatorSelector />
          <RiskConfigForm />
          <PortfolioConfigForm />
          <ExecutionConfigForm />
        </div>
        <div className="space-y-6">
          <ValidationErrors errors={validationErrors} />
          <StrategyJsonViewer payload={payload} />
        </div>
      </div>
    </div>
  );
}
