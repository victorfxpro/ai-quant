const indicatorOptions = ["SMA", "EMA", "RSI", "MACD", "Bollinger Bands", "ATR"];

export function IndicatorSelector() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-4">
      <h3 className="font-semibold text-white">Indicator Selector</h3>
      <div className="mt-3 flex flex-wrap gap-2 text-sm text-slate-300">
        {indicatorOptions.map((option) => (
          <span key={option} className="rounded-full border border-slate-700 px-3 py-1">
            {option}
          </span>
        ))}
      </div>
    </section>
  );
}
