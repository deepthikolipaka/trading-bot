from decimal import Decimal, InvalidOperation
from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}

def validate_symbol(symbol: str) -> str:
    s = symbol.strip().upper()
    if not s or not s.isalnum():
        raise ValueError(f"Invalid symbol '{symbol}'. Use alphanumeric only (e.g. BTCUSDT).")
    return s

def validate_side(side: str) -> str:
    s = side.strip().upper()
    if s not in VALID_SIDES:
        raise ValueError(f"Invalid side '{s}'. Must be BUY or SELL.")
    return s

def validate_order_type(order_type: str) -> str:
    t = order_type.strip().upper()
    if t not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{t}'. Must be MARKET, LIMIT, or STOP_LIMIT.")
    return t

def validate_quantity(quantity) -> str:
    try:
        qty = Decimal(str(quantity))
    except InvalidOperation:
        raise ValueError(f"Invalid quantity '{quantity}'.")
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return str(qty.normalize())

def validate_price(price) -> Optional[str]:
    if price is None:
        return None
    try:
        p = Decimal(str(price))
    except InvalidOperation:
        raise ValueError(f"Invalid price '{price}'.")
    if p <= 0:
        raise ValueError("Price must be greater than zero.")
    return str(p.normalize())

def validate_order_params(symbol, side, order_type, quantity, price=None, stop_price=None) -> dict:
    cleaned = {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validate_order_type(order_type),
        "quantity": validate_quantity(quantity),
        "price": None,
        "stop_price": None,
    }
    ot = cleaned["order_type"]
    if ot == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        cleaned["price"] = validate_price(price)
    if ot == "STOP_LIMIT":
        if price is None or stop_price is None:
            raise ValueError("Both --price and --stop-price are required for STOP_LIMIT orders.")
        cleaned["price"] = validate_price(price)
        cleaned["stop_price"] = validate_price(stop_price)
    return cleaned