import { AIGenerationResponse, AIImprovementResponse, AIVariantsResponse, AIExplanationResponse } from "../../lib/api/client";
import { RiskDisclaimer } from "../disclaimers/RiskDisclaimer";
import { StrategyJsonViewer } from "../strategy-builder/StrategyJsonViewer";
import { ValidationErrors } from "../strategy-builder/ValidationErrors";

type AIChatBuilderProps = {
  prompt?: string;
  generation?: AIGenerationResponse | null;
  explanation?: AIExplanationResponse | null;
  improvements?: AIImprovementResponse | null;
  variants?: AIVariantsResponse | null;
};

const fallbackPrompt = "Generate a conservative trend-following strategy for large-cap stocks.";

export function AIChatBuilder({
  prompt = fallbackPrompt,
  generation = null,
  explanation = null,
  improvements = null,
  variants = null,
}: AIChatBuilderProps) {
  const generatedStrategy = generation?.strategy ?? {
    schema_version: "1.0.0",
    name: "AI: Trend strategy",
    description: "AI-generated strategy placeholder for review",
    market_universe: {
      market_type: "stock",
      provider: "yfinance",
      symbols: ["AAPL"],
      timeframe: "1d",
    },
  };

  const warnings = generation?.warnings ?? [
    "This is not financial advice.",
    "Backtests do not guarantee future performance.",
    "Generated strategies require schema validation before use.",
  ];

  const explanationItems = explanation?.explanation
    ? [explanation.explanation]
    : [
        "Entry logic can use trend-following indicators to identify simulated trade opportunities.",
        "Exit logic should include explicit stop and take-profit controls.",
        "Variants should be reviewed for overfitting risk before backtesting.",
      ];

  const improvementItems = improvements?.improvements ?? [
    "Review generated improvements after backend AI analysis is available.",
  ];

  const variantNames = variants?.variants?.map((item) => String(item.name ?? "Strategy Variant")) ?? [
    "Trend Strategy Conservative",
    "Trend Strategy Aggressive",
  ];

  const validationErrors = generation?.validation?.errors?.map((item) => item.msg ?? "Unknown validation issue") ?? [];

  return (
    <div className="space-y-6">
      <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
        <h2 className="text-xl font-semibold text-white">AI Strategy Builder</h2>
        <p className="mt-2 text-sm text-slate-400">
          Describe a trading idea in plain English and review the generated simulation-only strategy before saving.
        </p>
        <textarea
          defaultValue={prompt}
          placeholder={fallbackPrompt}
          className="mt-4 min-h-32 w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-sm text-slate-100"
        />
        <div className="mt-4 flex flex-wrap gap-3">
          <button className="rounded-lg bg-cyan-500 px-4 py-2 text-sm font-medium text-slate-950">Generate Strategy</button>
          <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200">Generate Variants</button>
          <button className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200">Improve Strategy</button>
          <button className="rounded-lg border border-emerald-700 px-4 py-2 text-sm text-emerald-200">Save Generated Strategy</button>
        </div>
      </section>

      <RiskDisclaimer items={warnings} />

      <section className="grid gap-6 xl:grid-cols-[1.4fr_1fr]">
        <StrategyJsonViewer payload={generatedStrategy} />
        <div className="space-y-6">
          <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
            <h3 className="font-semibold text-white">AI Explanation</h3>
            <ul className="mt-3 list-disc space-y-2 pl-5 text-sm text-slate-300">
              {explanationItems.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>
          <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
            <h3 className="font-semibold text-white">Suggested Improvements</h3>
            <ul className="mt-3 list-disc space-y-2 pl-5 text-sm text-slate-300">
              {improvementItems.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>
          <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
            <h3 className="font-semibold text-white">Generated Variants</h3>
            <ul className="mt-3 list-disc space-y-2 pl-5 text-sm text-slate-300">
              {variantNames.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>
          <ValidationErrors errors={validationErrors} />
        </div>
      </section>
    </div>
  );
}
