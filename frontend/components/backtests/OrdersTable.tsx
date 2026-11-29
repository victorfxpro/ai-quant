const orders = [
  { symbol: "AAPL", type: "Market", status: "Filled" },
  { symbol: "MSFT", type: "Stop", status: "Cancelled" },
];

export function OrdersTable() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Orders</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Symbol</th>
            <th className="pb-2">Type</th>
            <th className="pb-2">Status</th>
          </tr>
        </thead>
        <tbody>
          {orders.map((order) => (
            <tr key={`${order.symbol}-${order.type}-${order.status}`} className="border-t border-slate-800">
              <td className="py-2">{order.symbol}</td>
              <td className="py-2">{order.type}</td>
              <td className="py-2">{order.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
