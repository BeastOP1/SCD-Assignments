import re

REQUIRED_SUBJECTS = 3


def validate_student_id(student_id):
    """Format + Presence check for Student ID """
    if not student_id or not isinstance(student_id, str):
        return False, "Student ID is required and must be text."
    if not re.fullmatch(r"STD-\d{3}", student_id.strip()):
        return False, "Student ID must follow format STD-XXX (e.g., STD-101)."
    return True, None


def validate_mark(mark):
    """Validates a single mark across Presence, Type, and Range dimensions."""
    # 1. Presence check
    if mark is None:
        return False, "Mark cannot be missing (None)."

    # 2. Type check
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        return False, f"Invalid type ({type(mark).__name__}): mark must be numeric."

    # 3. Range check (0 to 100 inclusive)
    if mark < 0 or mark > 100:
        return False, f"Mark {mark} is out of valid range (0–100)."

    return True, None


def validate_marks_collection(marks, expected_count=REQUIRED_SUBJECTS):
    """Validates presence, required count, and each individual mark."""
    if not marks:
        return False, "Marks list cannot be empty."

    if len(marks) != expected_count:
        return False, f"Expected {expected_count} subject marks, received {len(marks)}."

    for idx, mark in enumerate(marks, start=1):
        is_valid, error = validate_mark(mark)
        if not is_valid:
            return False, f"Subject {idx}: {error}"

    return True, None