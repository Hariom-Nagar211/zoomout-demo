import { cartBadge } from './components/cartBadge';
import { cartPage } from './pages/cartPage';
import { checkoutPage } from './pages/checkoutPage';
import { orderPage, ordersPage } from './pages/ordersPage';
import { productsPage } from './pages/productsPage';

const root = document.getElementById('app') as HTMLElement;
document.getElementById('cart-link')?.replaceWith(cartBadge());

/** Shows the page for the current #/ address. */
async function route(): Promise<void> {
  const path = location.hash.replace(/^#/, '') || '/';
  const order = path.match(/^\/orders\/(\d+)$/);
  if (order) return orderPage(root, Number(order[1]));
  switch (path) {
    case '/cart': return cartPage(root);
    case '/checkout': return checkoutPage(root);
    case '/orders': return ordersPage(root);
    default: return productsPage(root);
  }
}

window.addEventListener('hashchange', () => void route());
void route();
