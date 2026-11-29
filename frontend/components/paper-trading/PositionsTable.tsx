type PositionsTableProps = {
  positions?: Array<Record<string, unknown>>;
};

const defaultPositions = [
  { symbol_ref: "AAPL", side: "Long", realized_pnl: 120 },
  { symbol_ref: "BTC/USDT", side: "Long", realized_pnl: 55 },
];

export function PositionsTable({ positions = defaultPositions }: PositionsTableProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Positions</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Symbol</th>
            <th className="pb-2">Side</th>
            <th className="pb-2">PnL</th>
          </tr>
        </thead>
        <tbody>
          {positions.map((position, index) => (
            <tr key={`${position.symbol_ref ?? index}-${position.side ?? "side"}`} className="border-t border-slate-800">
              <td className="py-2">{String(position.symbol_ref ?? position.symbol ?? "n/a")}</td>
              <td className="py-2">{String(position.side ?? "n/a")}</td>
              <td className="py-2">{String(position.realized_pnl ?? position.pnl ?? "n/a")}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
