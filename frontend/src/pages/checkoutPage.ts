import { api } from '../api/client';
import type { Order, Payment } from '../api/types';
import { cart } from '../cart/cartStore';
import { formatPrice } from '../components/price';

export function checkoutPage(root: HTMLElement): void {
  root.innerHTML = `
    <h2>Checkout</h2>
    <p>Total: ${formatPrice(cart.totalCents())}</p>
    <form>
      <label>Card token <input name="card" value="tok_visa" required></label>
      <button type="submit">Pay now</button>
    </form>
    <p class="error" hidden></p>
  `;
  const form = root.querySelector('form') as HTMLFormElement;
  const error = root.querySelector('.error') as HTMLElement;

  form.onsubmit = async (event) => {
    event.preventDefault();
    try {
      const items = cart.items().map((i) => ({ product_id: i.product.id, quantity: i.quantity }));
      const order = await api.post<Order>('/api/orders', { items });
      const card = new FormData(form).get('card') as string;
      await api.post<Payment>('/api/payments', { order_id: order.id, card_token: card });
      cart.clear();
      location.hash = `#/orders/${order.id}`;
    } catch (e) {
      error.hidden = false;
      error.textContent = (e as Error).message;
    }
  };
}
