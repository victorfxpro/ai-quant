import { EmptyState } from "../common/EmptyState";
import { ErrorState } from "../common/ErrorState";
import { LoadingState } from "../common/LoadingState";
import { MarketPreviewResponse, MarketSymbol } from "../../lib/api/client";
import { MarketTypeBadge } from "./MarketTypeBadge";
import { ProviderBadge } from "./ProviderBadge";
import { SymbolSearch } from "./SymbolSearch";

type MarketBrowserProps = {
  symbols?: MarketSymbol[];
  preview?: MarketPreviewResponse | null;
};

const fallbackSymbols: MarketSymbol[] = [
  {
    symbol: "AAPL",
    display_name: "AAPL via yfinance",
    provider: "yfinance",
    market_type: "stock",
    exchange: "SMART",
    currency: "USD",
    timezone: "America/New_York",
    tradable: true,
    supports_intraday: true,
    supports_shorting: true,
  },
  {
    symbol: "BTC/USDT",
    display_name: "BTC/USDT via ccxt",
    provider: "ccxt",
    market_type: "crypto",
    exchange: "BINANCE",
    currency: "USD",
    timezone: "UTC",
    tradable: true,
    supports_intraday: true,
    supports_shorting: true,
  },
];

const fallbackPreview: MarketPreviewResponse = {
  source: "fallback",
  payload: [{ close: 100.5 }, { close: 101.5 }],
};

const watchlist = ["AAPL", "BTC/USDT"];

export function MarketBrowser({ symbols = fallbackSymbols, preview = fallbackPreview }: MarketBrowserProps) {
  return (
    <section className="space-y-6">
      <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-6">
        <SymbolSearch query={symbols[0]?.symbol ?? "AAPL"} />
      </div>
      <div className="grid gap-4 xl:grid-cols-[2fr_1fr]">
        <div className="grid gap-4 md:grid-cols-2">
          {symbols.map((item) => (
            <article key={`${item.provider}-${item.symbol}`} className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
              <div className="flex items-center gap-3">
                <h2 className="text-lg font-semibold">{item.symbol}</h2>
                <ProviderBadge provider={item.provider} />
                <MarketTypeBadge marketType={item.market_type} />
              </div>
              <p className="mt-3 text-sm text-slate-400">{item.display_name}</p>
              <p className="mt-2 text-xs text-slate-500">Exchange: {item.exchange} · Currency: {item.currency}</p>
            </article>
          ))}
          {preview ? (
            <LoadingState label={`Preview source: ${preview.source} · Candles loaded: ${preview.payload.length}`} />
          ) : (
            <LoadingState label="Loading preview candles from the backend API." />
          )}
          <ErrorState message="Unsupported market/provider combinations from backend validation should surface here." />
        </div>
        <aside className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
          <h2 className="text-lg font-semibold">Watchlist</h2>
          {watchlist.length ? (
            <ul className="mt-4 space-y-2 text-sm text-slate-300">
              {watchlist.map((item) => (
                <li key={item} className="rounded-lg border border-slate-800 px-3 py-2">{item}</li>
              ))}
            </ul>
          ) : (
            <div className="mt-4">
              <EmptyState message="No symbols saved to the watchlist yet." />
            </div>
          )}
        </aside>
      </div>
    </section>
  );
}
