type OrdersTableProps = {
  orders?: Array<Record<string, unknown>>;
};

const defaultOrders = [
  { symbol_ref: "AAPL", side: "Buy", status: "Filled" },
  { symbol_ref: "BTC/USDT", side: "Sell", status: "Queued" },
];

export function OrdersTable({ orders = defaultOrders }: OrdersTableProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Orders</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Symbol</th>
            <th className="pb-2">Side</th>
            <th className="pb-2">Status</th>
          </tr>
        </thead>
        <tbody>
          {orders.map((order, index) => (
            <tr key={`${order.symbol_ref ?? index}-${order.side ?? "side"}`} className="border-t border-slate-800">
              <td className="py-2">{String(order.symbol_ref ?? order.symbol ?? "n/a")}</td>
              <td className="py-2">{String(order.side ?? "n/a")}</td>
              <td className="py-2">{String(order.status ?? "n/a")}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
