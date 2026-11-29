import { AIChatBuilder } from "../../components/ai-builder/AIChatBuilder";
import { explainStrategy, generateStrategy, generateVariants, improveStrategy } from "../../lib/api/client";

const template = {
  schema_version: "1.0.0",
  name: "Template Trend Strategy",
  description: "Template strategy used for AI generation review",
  market_universe: {
    market_type: "stock",
    provider: "yfinance",
    symbols: ["AAPL"],
    timeframe: "1d",
  },
  entry_rule_groups: [{ logic: "AND", conditions: [], groups: [] }],
  exit_rule_groups: [{ logic: "AND", conditions: [], groups: [] }],
  indicators: [],
  risk_config: { settings: {} },
  portfolio_config: { max_positions: 1, rebalance: false, allocation_mode: "equal_weight" },
  execution_config: { mode: "backtest", allow_short: false, fees_bps: 0, slippage_bps: 0 },
  metadata: {},
};

export default async function AIBuilderPage() {
  const prompt = "Generate a conservative trend-following strategy for large-cap stocks.";

  let generation = null;
  let explanation = null;
  let improvements = null;
  let variants = null;

  try {
    generation = await generateStrategy(prompt, template);
    explanation = await explainStrategy(generation.strategy ?? template, prompt);
    improvements = await improveStrategy(generation.strategy ?? template, { max_drawdown: 12 }, prompt);
    variants = await generateVariants(generation.strategy ?? template, prompt);
  } catch {
    generation = null;
    explanation = null;
    improvements = null;
    variants = null;
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">AI builder</p>
        <h1 className="text-3xl font-bold">Generate and refine simulation-only strategies</h1>
      </div>
      <AIChatBuilder
        prompt={prompt}
        generation={generation}
        explanation={explanation}
        improvements={improvements}
        variants={variants}
      />
    </div>
  );
}
