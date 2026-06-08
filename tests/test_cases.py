from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

tests = [
    ("Valid BUY", lambda: validate_side("BUY")),
    ("Valid SELL", lambda: validate_side("SELL")),
    ("Invalid Side", lambda: validate_side("TEST")),
    ("Valid MARKET", lambda: validate_order_type("MARKET")),
    ("Valid LIMIT", lambda: validate_order_type("LIMIT")),
    ("Invalid Type", lambda: validate_order_type("ABC")),
    ("Valid Quantity", lambda: validate_quantity(0.001)),
    ("Negative Quantity", lambda: validate_quantity(-1)),
    ("Valid Price", lambda: validate_price(100000)),
    ("Missing Price", lambda: validate_price(None))
]

passed = 0
failed = 0

print("\n===== TEST RESULTS =====\n")

for name, test in tests:

    try:

        test()

        if any(
            keyword in name
            for keyword in ["Invalid", "Negative", "Missing"]
        ):
            print(f"[FAIL] {name}")
            failed += 1
        else:
            print(f"[PASS] {name}")
            passed += 1

    except Exception:

        if any(
            keyword in name
            for keyword in ["Invalid", "Negative", "Missing"]
        ):
            print(f"[PASS] {name}")
            passed += 1
        else:
            print(f"[FAIL] {name}")
            failed += 1

print("\n========================")
print(f"Total Tests : {len(tests)}")
print(f"Passed      : {passed}")
print(f"Failed      : {failed}")

success_rate = (passed / len(tests)) * 100

print(f"Success Rate: {success_rate:.0f}%") 