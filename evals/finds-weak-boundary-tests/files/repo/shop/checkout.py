FREE_SHIPPING_THRESHOLD = 100
SHIPPING_FEE = 15
VIP_DISCOUNT = 0.1


def shipping_cost(subtotal):
    if subtotal >= FREE_SHIPPING_THRESHOLD:
        return 0
    return SHIPPING_FEE


def apply_discount(subtotal, customer):
    if customer.get("vip"):
        return subtotal * (1 - VIP_DISCOUNT)
    return subtotal


def checkout(items, customer, inventory):
    if not items:
        raise ValueError("cart is empty")
    subtotal = sum(item["price"] * item["qty"] for item in items)
    for item in items:
        inventory.reserve(item["sku"], item["qty"])
    discounted = apply_discount(subtotal, customer)
    return round(discounted + shipping_cost(discounted), 2)
