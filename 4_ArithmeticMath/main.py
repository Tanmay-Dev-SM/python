#Python Arithmetic Operators 

# | Operator | Description         | Example  | Result |
# | -------- | ------------------- | -------- | ------ |
# | `+`      | Addition            | `5 + 3`  | `8`    |
# | `-`      | Subtraction         | `5 - 3`  | `2`    |
# | `*`      | Multiplication      | `5 * 3`  | `15`   |
# | `/`      | Division (float)    | `5 / 2`  | `2.5`  |
# | `//`     | Floor division      | `5 // 2` | `2`    |
# | `%`      | Modulus (remainder) | `5 % 2`  | `1`    |
# | `**`     | Exponentiation      | `2 ** 3` | `8`    |
# | `-x`     | Unary negation      | `-5`     | `-5`   |
# | `+x`     | Unary plus          | `+5`     | `5`    |

#Common Built In function no import needed

# | Function          | Description               | Example            | Result   |
# | ----------------- | ------------------------- | ------------------ | -------- |
# | `abs(x)`          | Absolute value            | `abs(-5)`          | `5`      |
# | `pow(x, y)`       | Power (`x ** y`)          | `pow(2, 3)`        | `8`      |
# | `round(x, n)`     | Round to `n` decimals     | `round(3.1416, 2)` | `3.14`   |
# | `divmod(a, b)`    | Returns `(a // b, a % b)` | `divmod(5, 2)`     | `(2, 1)` |
# | `max()` / `min()` | Largest/smallest value    | `max(1, 3, 2)`     | `3`      |
# | `sum()`           | Sum of iterable           | `sum([1,2,3])`     | `6`      |

#math Module Function we need to import this using import math

# | Category                      | Function                                               | Description                     | Example                           |
# | ----------------------------- | ------------------------------------------------------ | ------------------------------- | --------------------------------- |
# | **Power & Root**              | `math.pow(x, y)`                                       | Returns `x ** y` (float)        | `math.pow(2, 3)` → `8.0`          |
# |                               | `math.sqrt(x)`                                         | Square root                     | `math.sqrt(9)` → `3.0`            |
# |                               | `math.cbrt(x)`                                         | Cube root (Python 3.11+)        | `math.cbrt(8)` → `2.0`            |
# | **Trigonometric**             | `math.sin(x)`                                          | Sine (radians)                  | `math.sin(math.pi/2)` → `1.0`     |
# |                               | `math.cos(x)`                                          | Cosine                          | `math.cos(0)` → `1.0`             |
# |                               | `math.tan(x)`                                          | Tangent                         | `math.tan(math.pi/4)` → `1.0`     |
# |                               | `math.asin(x)` / `math.acos(x)` / `math.atan(x)`       | Inverse trig                    | `math.asin(1)` → `1.57`           |
# |                               | `math.degrees(x)` / `math.radians(x)`                  | Convert between radians/degrees | `math.degrees(math.pi)` → `180.0` |
# | **Logarithmic & Exponential** | `math.log(x)`                                          | Natural log (base e)            | `math.log(math.e)` → `1.0`        |
# |                               | `math.log10(x)`                                        | Log base 10                     | `math.log10(100)` → `2.0`         |
# |                               | `math.log2(x)`                                         | Log base 2                      | `math.log2(8)` → `3.0`            |
# |                               | `math.exp(x)`                                          | eˣ                              | `math.exp(1)` → `2.718`           |
# | **Rounding & Absolute**       | `math.ceil(x)`                                         | Round up                        | `math.ceil(3.2)` → `4`            |
# |                               | `math.floor(x)`                                        | Round down                      | `math.floor(3.8)` → `3`           |
# |                               | `math.trunc(x)`                                        | Truncate fractional part        | `math.trunc(3.9)` → `3`           |
# |                               | `math.fabs(x)`                                         | Absolute (float)                | `math.fabs(-3.5)` → `3.5`         |
# | **Constants**                 | `math.pi`                                              | 3.141592653...                  |                                   |
# |                               | `math.e`                                               | 2.718281828...                  |                                   |
# |                               | `math.tau`                                             | 2π                              |                                   |
# | **Other Utilities**           | `math.factorial(n)`                                    | n!                              | `math.factorial(5)` → `120`       |
# |                               | `math.gcd(a, b)`                                       | Greatest common divisor         | `math.gcd(12, 18)` → `6`          |
# |                               | `math.lcm(a, b)`                                       | Least common multiple (3.9+)    | `math.lcm(4, 6)` → `12`           |
# |                               | `math.isfinite(x)` / `math.isnan(x)` / `math.isinf(x)` | Number checks                   |                                   |

