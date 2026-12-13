import { cart } from '../cart/cartStore';

/** The cart link in the header, with the number of items. */
export function cartBadge(): HTMLElement {
  const link = document.createElement('a');
  link.href = '#/cart';
  const render = () => { link.textContent = `Cart (${cart.count()})`; };
  render();
  cart.subscribe(render);
  return link;
}
