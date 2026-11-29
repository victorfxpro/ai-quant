import Link from "next/link";

import { RiskDisclaimer } from "../../components/disclaimers/RiskDisclaimer";
import { BotStatusBadge } from "../../components/paper-trading/BotStatusBadge";
import { PaperAccountSummary } from "../../components/paper-trading/PaperAccountSummary";
import { PaperBotControls } from "../../components/paper-trading/PaperBotControls";
import { RiskLimitDisplay } from "../../components/paper-trading/RiskLimitDisplay";
import { createPaperAccount, createPaperBot, listPaperAccounts, listPaperBots } from "../../lib/api/client";

export default async function PaperTradingPage() {
  let accounts = [];
  let bots = [];
  try {
    accounts = await listPaperAccounts();
    if (!accounts.length) {
      const created = await createPaperAccount({ name: "Main Paper", starting_cash: 10000, base_currency: "USD" });
      accounts = [created];
    }
    bots = await listPaperBots();
    if (!bots.length && accounts[0]) {
      const createdBot = await createPaperBot({
        paper_account_id: accounts[0].id,
        strategy_version_id: 1,
        provider_name: "mock",
      });
      bots = [createdBot];
    }
  } catch {
    accounts = [];
    bots = [];
  }

  const account = accounts[0];

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Paper trading</p>
        <h1 className="text-3xl font-bold">Supervise simulation-only paper bots</h1>
      </div>
      <RiskDisclaimer />
      <PaperAccountSummary
        currentCash={account ? `$${account.current_cash}` : "$0"}
        currentEquity={account ? `$${account.current_equity}` : "$0"}
        openPositions={String(bots.length)}
      />
      <RiskLimitDisplay />
      <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
        <div className="flex items-center justify-between gap-4">
          <h2 className="text-xl font-semibold text-white">Bot List</h2>
          <PaperBotControls />
        </div>
        <div className="mt-4 grid gap-4">
          {bots.map((bot) => (
            <Link key={bot.id} href={`/paper-trading/bots/${bot.id}`} className="rounded-xl border border-slate-800 px-4 py-4">
              <div className="flex items-center justify-between gap-3">
                <div>
                  <h3 className="font-semibold text-white">Bot #{bot.id}</h3>
                  <p className="mt-1 text-sm text-slate-400">Provider: {bot.provider_name}</p>
                </div>
                <BotStatusBadge status={bot.status} />
              </div>
            </Link>
          ))}
        </div>
      </section>
    </div>
  );
}
