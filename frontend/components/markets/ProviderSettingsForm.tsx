import { getProviders } from "../../lib/api/client";
import { ProviderBadge } from "./ProviderBadge";

type ProviderSettingsFormProps = {
  providers?: Awaited<ReturnType<typeof getProviders>>["configurations"];
  health?: Awaited<ReturnType<typeof getProviders>>["health"];
};

const fallbackProviders = [
  { provider_name: "mock", enabled: true, priority: 0, market_types_supported: ["crypto", "stock", "etf"] },
  { provider_name: "yfinance", enabled: true, priority: 0, market_types_supported: ["stock", "etf", "index", "future"] },
  { provider_name: "ccxt", enabled: true, priority: 0, market_types_supported: ["crypto"] },
];

const fallbackHealth = [
  { provider: "mock", healthy: true },
  { provider: "yfinance", healthy: true },
  { provider: "ccxt", healthy: true },
];

export function ProviderSettingsForm({ providers = fallbackProviders, health = fallbackHealth }: ProviderSettingsFormProps) {
  return (
    <section className="space-y-6 rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
      <div>
        <h2 className="text-xl font-semibold">Provider Settings</h2>
        <p className="mt-2 text-sm text-slate-400">
          Configure local provider preferences and review capability coverage returned by the backend APIs.
        </p>
      </div>
      <div className="space-y-4">
        {providers.map((item) => {
          const status = health.find((candidate) => candidate.provider === item.provider_name);
          return (
            <article key={item.provider_name} className="rounded-xl border border-slate-800 bg-slate-950/60 p-4">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-3">
                  <ProviderBadge provider={item.provider_name} />
                  <span className={status?.healthy ? "text-sm text-emerald-300" : "text-sm text-amber-300"}>
                    {status?.healthy ? "healthy" : "attention"}
                  </span>
                </div>
                <button className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-200">
                  Save Local Preferences
                </button>
              </div>
              <p className="mt-3 text-sm text-slate-400">Markets: {(item.market_types_supported ?? []).join(", ")}</p>
            </article>
          );
        })}
      </div>
    </section>
  );
}
