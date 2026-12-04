export function discountFor(order) {
  if (order.total >= 500) return order.total * 0.1;
  return 0;
}

export function finalPrice(order) {
  try {
    if (order.total < 0) throw new RangeError("negative total");
    const discount = order.total >= 500 ? order.total * 0.1 : 0;
    return order.total - discount;
  } catch (e) {
    return 0;
  }
}
