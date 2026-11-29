type BacktestRunFormProps = {
  status?: string;
  finalEquity?: string;
};

export function BacktestRunForm({ status = "ready", finalEquity = "$10,000" }: BacktestRunFormProps) {
  return (
    <section className="space-y-4 rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <div>
        <h3 className="font-semibold text-white">Run Backtest</h3>
        <p className="mt-2 text-sm text-slate-400">Choose provider, symbol, timeframe, and simulation assumptions before starting a backtest.</p>
      </div>
      <div className="grid gap-4 md:grid-cols-2">
        <label className="space-y-2 text-sm text-slate-200">
          <span>Provider</span>
          <select className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white" defaultValue="mock">
            <option>mock</option>
            <option>yfinance</option>
            <option>ccxt</option>
          </select>
        </label>
        <label className="space-y-2 text-sm text-slate-200">
          <span>Symbol</span>
          <input className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white" defaultValue="MOCK-USD" />
        </label>
        <label className="space-y-2 text-sm text-slate-200">
          <span>Timeframe</span>
          <input className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white" defaultValue="1d" />
        </label>
        <label className="space-y-2 text-sm text-slate-200">
          <span>Initial Capital</span>
          <input className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white" defaultValue="10000" />
        </label>
      </div>
      <div className="rounded-xl border border-slate-800 bg-slate-950/70 px-4 py-3 text-sm text-slate-300">
        Status: <span className="font-medium text-white">{status}</span> · Final Equity Preview: <span className="font-medium text-white">{finalEquity}</span>
      </div>
      <button className="rounded-lg bg-cyan-500 px-4 py-2 text-sm font-medium text-slate-950">Start Backtest</button>
    </section>
  );
}
