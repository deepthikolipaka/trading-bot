from .client import BinanceClient
from .validators import validate_order_params
from .logging_config import get_logger

logger = get_logger("orders")

def build_order_payload(validated: dict) -> dict:
    payload = {
        "symbol": validated["symbol"],
        "side": validated["side"],
        "type": validated["order_type"],
        "quantity": validated["quantity"],
    }
    if validated["order_type"] == "LIMIT":
        payload["price"] = validated["price"]
        payload["timeInForce"] = "GTC"
    if validated["order_type"] == "STOP_LIMIT":
        payload["price"] = validated["price"]
        payload["stopPrice"] = validated["stop_price"]
        payload["timeInForce"] = "GTC"
    return payload

def place_order(client: BinanceClient, symbol, side, order_type, quantity, price=None, stop_price=None):
    logger.info("Validating order params...")
    validated = validate_order_params(symbol, side, order_type, quantity, price, stop_price)
    payload = build_order_payload(validated)

    print("\n" + "="*50)
    print("  ORDER REQUEST SUMMARY")
    print("="*50)
    for k, v in payload.items():
        print(f"  {k:<20}: {v}")
    print("="*50 + "\n")

    logger.info("Placing %s %s order | qty=%s price=%s",
                order_type, side, validated["quantity"], validated.get("price"))
    response = client.place_order(payload)

    print("="*50)
    print("  ORDER RESPONSE")
    print("="*50)
    for field in ["orderId", "symbol", "status", "type", "side", "origQty", "executedQty", "avgPrice", "price"]:
        if field in response:
            print(f"  {field:<20}: {response[field]}")
    print("="*50)

    status = response.get("status", "UNKNOWN")
    if status in ("NEW", "PARTIALLY_FILLED", "FILLED"):
        print(f"\n    Order placed successfully! Status: {status}\n")
        logger.info("Order SUCCESS | orderId=%s status=%s executedQty=%s",
                    response.get("orderId"), status, response.get("executedQty"))
    else:
        print(f"\n    Unexpected status: {status}\n")
        logger.warning("Unexpected order status: %s", status)

    return response