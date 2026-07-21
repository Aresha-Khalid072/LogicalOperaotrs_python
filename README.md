# Python Conditionals & Ternary Operators

A quick reference script covering `or`/`and`/`not` logic and conditional
(ternary) expressions in Python.

## 1. `or` — at least one condition must be true

```python
temp = 25
is_raining = False
if temp > 35 or temp < 0 or is_raining:
    print("Outdoor event is cancelled")
else:
    print("Outdoor event is still scheduled")
```

With `temp = 25` and `is_raining = False`, none of the three conditions
are true, so the `else` branch runs.

**Output:** `Outdoor event is still scheduled`

## 2. `and` / `not` — all conditions must be true

```python
temp = 38
is_sunny = False
if temp >= 25 and is_sunny:
    print("It is hot Outside")
elif temp <= 0 and is_sunny:
    print("it is cold outside")
elif temp >= 28 and not is_sunny:
    print("it is warm outside")
```

- `not is_sunny` inverts `False` to `True`.
- The first two branches fail because `is_sunny` is `False`.
- The third branch passes: `temp >= 28` is `True` and `not is_sunny` is `True`.

**Output:** `it is warm outside`

## 3. Conditional expressions (ternary operator)

Shorthand for a simple if/else, in the form:

```python
X if condition else Y
```

### Examples

| Code | Meaning | Output |
|---|---|---|
| `"Positive" if num > 5 else "Negative"` (`num = 5`) | `num` is not `> 5` | `Negative` |
| `"Even" if num % 2 == 0 else "Odd"` (`num = 5`) | `5 % 2 = 1`, not even | `Odd` |
| `a if a > b else b` (`a=6, b=7`) | returns the larger value | `7` |
| `a if a < b else b` (`a=6, b=7`) | returns the smaller value | `6` |
| `"Adult" if age >= 25 else "Child"` (`age = 25`) | `25 >= 25` is `True` | `Adult` |
| `"HOT" if temperature > 20 else "COLD"` (`temperature = 30`) | `30 > 20` is `True` | `HOT` |
| `"Full Access" if user_role == "Admin" else "Access Limited"` (`user_role = "Admin"`) | matches `"Admin"` | `Full Access` |

## Full Script Output

Running the complete script prints, in order:

```
Outdoor event is still scheduled
it is warm outside
Negative
Odd
7
6
Adult
HOT
Full Access
```

## Key Takeaways

- `or` needs **just one** true condition to trigger the `if` block.
- `and` needs **all** conditions to be true.
- `not` flips a boolean (`True` ↔ `False`).
- The ternary operator (`X if condition else Y`) is a one-line shortcut
  for simple if/else logic — handy for assigning a value based on a
  condition without writing a full multi-line block.