export interface Product {
  id: number;
  name: string;
  price_cents: number;
  stock: number;
}

export interface OrderLine {
  product_id: number;
  quantity: number;
  price_cents: number;
}

export interface Order {
  id: number;
  status: 'pending' | 'paid';
  total_cents: number;
  lines: OrderLine[];
}

export interface Payment {
  order_id: number;
  charge_id: string;
  amount_cents: number;
}
