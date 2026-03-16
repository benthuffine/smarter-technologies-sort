# Smarter Technologies – Package Sorting Function

Solution to the Smarter Technologies / Thoughtful AI robotic automation take-home screen.

## Problem

Write a function for a robotic arm that dispatches packages to the correct stack based on volume and mass.

**Sorting rules:**
- **STANDARD** – not bulky and not heavy
- **SPECIAL** – bulky or heavy (but not both)
- **REJECTED** – both bulky and heavy

A package is **bulky** if its volume ≥ 1,000,000 cm³ or any single dimension ≥ 150 cm.  
A package is **heavy** if its mass ≥ 20 kg.

## Run
```bash
python main.py
```

No dependencies. Requires Python 3.6+.

## Example
```python
sort(10, 10, 10, 5)    # → "STANDARD"
sort(10, 10, 10, 20)   # → "SPECIAL"  (heavy)
sort(100, 100, 100, 5) # → "SPECIAL"  (bulky by volume)
sort(150, 10, 10, 25)  # → "REJECTED" (bulky by dimension + heavy)
```