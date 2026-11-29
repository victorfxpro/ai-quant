import { RiskDisclaimer } from "../components/disclaimers/RiskDisclaimer";
import { ActivePaperBotsCard } from "../components/dashboard/ActivePaperBotsCard";
import { PaperAccountSummary } from "../components/paper-trading/PaperAccountSummary";
import { ProviderStatusCard } from "../components/dashboard/ProviderStatusCard";
import { RecentBacktestsCard } from "../components/dashboard/RecentBacktestsCard";
import { RecentLogsCard } from "../components/dashboard/RecentLogsCard";
import { SavedStrategiesCard } from "../components/dashboard/SavedStrategiesCard";

export default function HomePage() {
  return (
    <section className="space-y-6">
      <div className="space-y-4">
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Local-first</p>
        <h1 className="text-4xl font-bold">Personal AI Quant Trading MVP</h1>
        <p className="max-w-2xl text-slate-300">
          Configure providers, design no-code strategies, run simulations, and monitor paper trading locally.
        </p>
      </div>
      <RiskDisclaimer />
      <PaperAccountSummary />
      <div className="grid gap-6 xl:grid-cols-2">
        <ProviderStatusCard />
        <SavedStrategiesCard />
        <RecentBacktestsCard />
        <ActivePaperBotsCard />
      </div>
      <RecentLogsCard />
    </section>
  );
}
