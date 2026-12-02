import { findOrder } from './order-service';

export function refundAmount(orderId: string): number {
  const order = findOrder(orderId);
  return order.amount * 0.9;
}
