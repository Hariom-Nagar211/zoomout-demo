import { cart } from '../cart/cartStore';
import { formatPrice } from '../components/price';

export function cartPage(root: HTMLElement): void {
  const items = cart.items();
  if (items.length === 0) {
    root.innerHTML = '<h2>Your cart</h2><p>Your cart is empty. <a href="#/">Browse products</a></p>';
    return;
  }
  root.innerHTML = `
    <h2>Your cart</h2>
    <ul class="cart-lines">
      ${items.map((i) => `
        <li>
          ${i.quantity} × ${i.product.name} — ${formatPrice(i.product.price_cents * i.quantity)}
          <button data-remove="${i.product.id}">Remove</button>
        </li>`).join('')}
    </ul>
    <p class="total">Total: ${formatPrice(cart.totalCents())}</p>
    <a class="button" href="#/checkout">Checkout</a>
  `;
  root.querySelectorAll<HTMLButtonElement>('[data-remove]').forEach((b) => {
    b.onclick = () => { cart.remove(Number(b.dataset.remove)); cartPage(root); };
  });
}
