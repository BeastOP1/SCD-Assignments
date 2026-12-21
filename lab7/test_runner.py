from validator import validate_mark, validate_student_id
from marks_service import calculate_average
from order_challenge import validate_order_quantity, calculate_order_total


def run_tests():
    print("=== 1. MARK BOUNDARY TEST MATRIX (0–100) ===")
    mark_cases = [
        (-1, False, "Below minimum"),
        (0, True, "At minimum"),
        (75, True, "Typical valid"),
        (100, True, "At maximum"),
        (101, False, "Above maximum"),
        (None, False, "Missing (None)"),
        ("80", False, "Wrong type (str)"),
        (True, False, "Wrong type (bool trap)"),
    ]
    for value, expected, label in mark_cases:
        actual, err = validate_mark(value)
        status = "PASS" if actual == expected else "FAIL"
        print(f"[{status}] {label:22} | input={str(value):6} | result={actual} ({err or 'OK'})")

    print("\n=== 2. COLLECTION & CONTRACT TESTS ===")
    for marks, label in [([], "Empty list"), ([75, 80], "Missing subject"), ([0, 75, 100], "Valid 3 subjects")]:
        avg, err = calculate_average(marks)
        print(f"• {label:18} -> avg={avg}, err={err}")

    print("\n=== 3. STUDENT ID FORMAT TEST ===")
    for sid in ["STD-101", "101", ""]:
        print(f"• ID={sid!r:10} -> {validate_student_id(sid)}")

    print("\n=== 4. CHALLENGE: ORDER QUANTITY BOUNDARIES (1–20) ===")
    for qty in [0, 1, 20, 21]:
        ok, err = validate_order_quantity(qty)
        print(f"• qty={qty:2} -> valid={ok} ({err or 'OK'})")
    print("• Sample total (qty=5, price=250):", calculate_order_total(5, 250))


if __name__ == "__main__":
    run_tests()