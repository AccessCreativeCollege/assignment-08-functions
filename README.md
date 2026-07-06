# Assignment 8: Functions

Practice writing clean, reusable functions with multiple parameters and return values.

## Your tasks

Open `task.py` and complete each function. Do not change the function names or parameters.

| Function | What it should do |
|----------|------------------|
| `multiply(a, b)` | Return the product of a and b |
| `is_even(number)` | Return True if even, False if odd |
| `clamp(value, minimum, maximum)` | Keep a value within a range |
| `celsius_to_fahrenheit(celsius)` | Convert temperature, rounded to 2dp |
| `is_palindrome(text)` | Return True if text reads same forwards and backwards |
| `apply_discount(price, percent)` | Apply a percentage discount |

## Clamp explained

Clamp keeps a value between a minimum and maximum:

```python
clamp(5, 1, 10)   # returns 5  (within range)
clamp(-3, 1, 10)  # returns 1  (too low, return minimum)
clamp(15, 1, 10)  # returns 10 (too high, return maximum)
```

## Rounding

Use Python's built-in `round()` function:

```python
round(98.6000001, 2)  # returns 98.6
```

## Running the tests yourself

```
pytest tests/ -v
```

## Submitting

```
git add .
git commit -m "Completed assignment 8"
git push
```
