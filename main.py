def sort(width, height, length, mass):
    """
    Dispatches a package to the correct stack based on its dimensions and mass.

    Args:
        width (float): Width of the package in cm
        height (float): Height of the package in cm
        length (float): Length of the package in cm
        mass (float): Mass of the package in kg

    Returns:
        str: The stack name — "STANDARD", "SPECIAL", or "REJECTED"
    """
    is_bulky = (width * height * length >= 1_000_000) or \
               (width >= 150 or height >= 150 or length >= 150)

    is_heavy = mass >= 20

    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


# --- Tests ---
if __name__ == "__main__":
    cases = [
        # (width, height, length, mass, expected)
        (10,  10,  10,   5,  "STANDARD"),   # small and light
        (10,  10,  10,  20,  "SPECIAL"),    # heavy only
        (100, 100, 100,  5,  "SPECIAL"),    # bulky by volume only
        (150,  10,  10,  5,  "SPECIAL"),    # bulky by dimension only
        (100, 100, 100, 20,  "REJECTED"),   # both bulky and heavy
        (150,  10,  10, 25,  "REJECTED"),   # bulky by dimension AND heavy
        (99,   99,  99, 19,  "STANDARD"),   # just under both thresholds
        (200,   1,   1,  1,  "SPECIAL"),    # single dimension >= 150
        (10,  200,   1, 30,  "REJECTED"),   # dimension bulky + heavy
    ]

    all_passed = True
    for w, h, l, m, expected in cases:
        result = sort(w, h, l, m)
        status = "✅" if result == expected else "❌"
        if result != expected:
            all_passed = False
        print(f"{status} sort({w}, {h}, {l}, {m}) → {result!r}  (expected {expected!r})")

    print()
    print("All tests passed! ✅" if all_passed else "Some tests FAILED ❌")