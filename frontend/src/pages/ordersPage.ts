import { api } from '../api/client';
import type { Order } from '../api/types';
import { formatPrice } from '../components/price';

export async function ordersPage(root: HTMLElement): Promise<void> {
  const orders = await api.get<Order[]>('/api/orders');
  root.innerHTML = `
    <h2>Your orders</h2>
    <ul>
      ${orders.map((o) => `
        <li><a href="#/orders/${o.id}">Order #${o.id}</a> · ${o.status} · ${formatPrice(o.total_cents)}</li>`).join('')}
    </ul>
  `;
}

export async function orderPage(root: HTMLElement, id: number): Promise<void> {
  const order = await api.get<Order>(`/api/orders/${id}`);
  root.innerHTML = `
    <h2>Order #${order.id}</h2>
    <p>Status: <strong>${order.status}</strong></p>
    <ul>
      ${order.lines.map((l) => `<li>${l.quantity} × product ${l.product_id} — ${formatPrice(l.price_cents * l.quantity)}</li>`).join('')}
    </ul>
    <p class="total">Total: ${formatPrice(order.total_cents)}</p>
  `;
}
