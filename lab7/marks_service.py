from validator import validate_marks_collection


def calculate_average(marks):
    """Calculates average marks with explicit Preconditions, Postconditions, and Assertion.

    Precondition:
        - `marks` is a non-empty list with all required subjects present and valid (0–100).
    Postcondition:
        - Returned average is guaranteed to satisfy 0 <= average <= 100.
    """
    # Input validation boundary (never use assert for untrusted/caller input)
    is_valid, error = validate_marks_collection(marks)
    if not is_valid:
        return None, error

    # Internal assumption check: validation already guaranteed len(marks) > 0
    assert len(marks) > 0, "Internal error: validated marks list must not be empty."

    average = sum(marks) / len(marks)

    # Postcondition check (internal invariant)
    assert 0 <= average <= 100, f"Postcondition violated: average {average} out of bounds."

    return round(average, 2), None