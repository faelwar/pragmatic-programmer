import { isValidCpf } from '../validation/document';

export interface Order {
  id: string;
  customerCpf: string;
  amount: number;
}

const orders = new Map<string, Order>();

export function createOrder(id: string, customerCpf: string, amount: number): Order {
  if (!isValidCpf(customerCpf)) throw new Error('invalid CPF');
  const order = { id, customerCpf, amount };
  orders.set(id, order);
  return order;
}

export function findOrder(id: string): Order {
  const order = orders.get(id);
  if (!order) throw new Error(`order ${id} not found`);
  return order;
}
