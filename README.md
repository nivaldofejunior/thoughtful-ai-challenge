# Package Implementation for Robotic Arm

This project contains a Python implementation of the `sort` function used to dispatch packages to the correct stack based on their dimensions and mass.

## Logic

- **Bulky**: Volume (Width x Height x Length) >= 1,000,000 cm³ OR any dimension >= 150 cm.
- **Heavy**: Mass >= 20 kg.

Stacks:
- **STANDARD**: Neither bulky nor heavy.
- **SPECIAL**: Either bulky or heavy.
- **REJECTED**: Both bulky and heavy.

## Usage

The main logic is in `main.py`.

```python
from main import sort

try:
    stack = sort(width, height, length, mass)
    print(stack)
except ValueError as e:
    print(e)
```

## Input Validation

The function checks that all dimensions and mass are strictly positive numbers. If any value is `<= 0`, a `ValueError` is raised.


## Running Tests

To run the unit tests:

```bash
python -m unittest test_main.py
```
