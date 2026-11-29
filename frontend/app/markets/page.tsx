import { MarketBrowser } from "../../components/markets/MarketBrowser";
import { previewMarketData, searchSymbols } from "../../lib/api/client";

export default async function MarketsPage() {
  let symbols = null;
  let preview = null;

  try {
    symbols = await searchSymbols("AAPL", { provider: "yfinance", marketType: "stock" });
    preview = await previewMarketData("AAPL", "1d", { provider: "yfinance", marketType: "stock" });
  } catch {
    symbols = null;
    preview = null;
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Market browser</p>
        <h1 className="text-3xl font-bold">Explore normalized market data</h1>
      </div>
      <MarketBrowser symbols={symbols ?? undefined} preview={preview ?? undefined} />
    </div>
  );
}
