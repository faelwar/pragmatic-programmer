import { describe, it, expect } from 'vitest';
import { createOrder, findOrder } from '../src/orders/order-service';

describe('order-service', () => {
  it('creates and finds an order', () => {
    createOrder('o1', '529.982.247-25', 100);
    expect(findOrder('o1').amount).toBe(100);
  });

  it('rejects an invalid CPF', () => {
    expect(() => createOrder('o2', '111.111.111-11', 10)).toThrow();
  });
});
