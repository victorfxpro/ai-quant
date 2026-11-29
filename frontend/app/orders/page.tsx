import { OrdersTable } from "../../components/paper-trading/OrdersTable";
import { listPaperOrders } from "../../lib/api/client";

export default async function OrdersPage() {
  let orders = [];
  try {
    orders = await listPaperOrders();
  } catch {
    orders = [];
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Orders</p>
        <h1 className="text-3xl font-bold">Review simulated order history</h1>
      </div>
      <OrdersTable orders={orders} />
    </div>
  );
}
