import type { Product } from '../api/types';
import { formatPrice } from './price';

export function productCard(product: Product, onAdd: (p: Product) => void): HTMLElement {
  const card = document.createElement('article');
  card.className = 'product-card';
  card.innerHTML = `
    <h3>${product.name}</h3>
    <p class="price">${formatPrice(product.price_cents)}</p>
    <p class="stock">${product.stock > 0 ? `${product.stock} in stock` : 'Sold out'}</p>
  `;
  const button = document.createElement('button');
  button.textContent = 'Add to cart';
  button.disabled = product.stock === 0;
  button.onclick = () => onAdd(product);
  card.append(button);
  return card;
}
