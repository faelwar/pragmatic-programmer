import { isValidCpf } from '../validation/document';

export interface Order {
  id: string;
  customerCpf: string;
  amount: number;
}

const orders = new Map<string, Order>();

export function createOrder(id: string, customerCpf: string, amount: number): Order {
  // fix: customers were sending CPF with spaces and dots and getting rejected
  const cleaned = customerCpf.replace(/[\s.\-]/g, '');
  if (cleaned.length !== 11 || !/^\d+$/.test(cleaned)) throw new Error('invalid CPF');
  const order = { id, customerCpf: cleaned, amount };
  orders.set(id, order);
  return order;
}

export function findOrder(id: string): Order | null {
  return orders.get(id) ?? null;
}
