def import_marks_from_file(filepath: str):
    """Reads student marks from a text file (one mark per line).

    Returns:
        tuple: (valid_marks_list, error_messages_list)
    """
    valid_marks = []
    errors = []

    try:
        # Context manager (`with`) ensures file cleanup safely (better than manual finally)
        with open(filepath, "r", encoding="utf-8") as file:
            for line_num, raw_line in enumerate(file, start=1):
                text = raw_line.strip()

                if not text:
                    errors.append(f"Line {line_num}: Blank line (missing mark).")
                    continue

                # Keep try block as small as practical
                try:
                    mark = float(text)
                except ValueError:
                    errors.append(f"Line {line_num}: Invalid number {text!r}. Expected numeric mark.")
                    continue

                # Week 7 range validation (distinct from conversion error)
                if not 0 <= mark <= 100:
                    errors.append(f"Line {line_num}: Mark {mark} out of valid range (0–100).")
                    continue

                valid_marks.append(mark)

    except FileNotFoundError:
        errors.append(f"File not found: {filepath!r}. Please verify the file path.")

    return valid_marks, errors


def main():
    marks, errors = import_marks_from_file("marks.txt")

    print("=== Import Summary ===")
    print(f"Valid marks ({len(marks)}): {marks}")

    if errors:
        print(f"\nErrors found ({len(errors)}):")
        for err in errors:
            print(f"  - {err}")


if __name__ == "__main__":
    main()