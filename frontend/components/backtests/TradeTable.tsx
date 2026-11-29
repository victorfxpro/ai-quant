const trades = [
  { symbol: "AAPL", side: "Long", pnl: "+120" },
  { symbol: "MSFT", side: "Long", pnl: "-40" },
];

export function TradeTable() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Trade History</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Symbol</th>
            <th className="pb-2">Side</th>
            <th className="pb-2">PnL</th>
          </tr>
        </thead>
        <tbody>
          {trades.map((trade) => (
            <tr key={`${trade.symbol}-${trade.side}-${trade.pnl}`} className="border-t border-slate-800">
              <td className="py-2">{trade.symbol}</td>
              <td className="py-2">{trade.side}</td>
              <td className="py-2">{trade.pnl}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
