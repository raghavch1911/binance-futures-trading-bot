def format_response(response):

    return {
        "order_id": response.get("orderId"),
        "status": response.get("status"),
        "executed_qty": response.get("executedQty"),
        "average_price": response.get("avgPrice")
    }