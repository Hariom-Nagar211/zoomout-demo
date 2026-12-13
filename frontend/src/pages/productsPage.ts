import { api } from '../api/client';
import type { Product } from '../api/types';
import { cart } from '../cart/cartStore';
import { productCard } from '../components/productCard';

export async function productsPage(root: HTMLElement): Promise<void> {
  root.innerHTML = '<h2>Products</h2><div class="grid"></div>';
  const grid = root.querySelector('.grid') as HTMLElement;
  const products = await api.get<Product[]>('/api/products');
  for (const product of products) grid.append(productCard(product, (p) => cart.add(p)));
}
