import type { Product } from '../api/types';

export interface CartItem {
  product: Product;
  quantity: number;
}

const KEY = 'corner-shop-cart';
type Listener = (items: CartItem[]) => void;
const listeners = new Set<Listener>();

let items: CartItem[] = JSON.parse(localStorage.getItem(KEY) ?? '[]');

function save(next: CartItem[]): void {
  items = next;
  localStorage.setItem(KEY, JSON.stringify(items));
  listeners.forEach((l) => l(items));
}

export const cart = {
  items: (): CartItem[] => items,
  add(product: Product): void {
    const found = items.find((i) => i.product.id === product.id);
    save(found
      ? items.map((i) => (i === found ? { ...i, quantity: i.quantity + 1 } : i))
      : [...items, { product, quantity: 1 }]);
  },
  remove(productId: number): void {
    save(items.filter((i) => i.product.id !== productId));
  },
  clear(): void {
    save([]);
  },
  totalCents: (): number => items.reduce((sum, i) => sum + i.product.price_cents * i.quantity, 0),
  count: (): number => items.reduce((sum, i) => sum + i.quantity, 0),
  subscribe(listener: Listener): () => void {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
};
