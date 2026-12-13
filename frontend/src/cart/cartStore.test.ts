import { beforeEach, describe, expect, it } from 'vitest';
import { cart } from './cartStore';

const mug = { id: 1, name: 'Ceramic mug', price_cents: 1200, stock: 40 };
const pen = { id: 4, name: 'Brass pen', price_cents: 2400, stock: 15 };

describe('cart', () => {
  beforeEach(() => cart.clear());

  it('adds up quantities of the same product', () => {
    cart.add(mug);
    cart.add(mug);
    expect(cart.count()).toBe(2);
    expect(cart.items()).toHaveLength(1);
  });

  it('totals every line', () => {
    cart.add(mug);
    cart.add(pen);
    expect(cart.totalCents()).toBe(3600);
  });
});
