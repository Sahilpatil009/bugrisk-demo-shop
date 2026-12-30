def calculate_subtotal(unit_price_cents: int, quantity: int) -> int:
    """Calculate the subtotal for the deployment smoke test."""
    if unit_price_cents < 0 or quantity < 0:
        raise ValueError('Price and quantity must be non-negative')
    return unit_price_cents * quantity
