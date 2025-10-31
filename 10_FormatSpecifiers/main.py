# these are some of the format specifiers which are used in f-strings

# | Specifier | Meaning                 | Example      | Output         |
# | --------- | ----------------------- | ------------ | -------------- |
# | `{x}`     | Default                 | `f"{x}"`     | `25.6789`      |
# | `{x:.2f}` | 2 decimal places        | `f"{x:.2f}"` | `25.68`        |
# | `{x:d}`   | Integer                 | `f"{x:d}"`   | `25`           |
# | `{x:b}`   | Binary                  | `f"{x:b}"`   | `11001`        |
# | `{x:x}`   | Hexadecimal (lowercase) | `f"{x:x}"`   | `19`           |
# | `{x:X}`   | Hexadecimal (uppercase) | `f"{x:X}"`   | `19`           |
# | `{x:>6}`  | Right align, width 6    | `f"{x:>6}"`  | `"    25"`     |
# | `{x:<6}`  | Left align, width 6     | `f"{x:<6}"`  | `"25    "`     |
# | `{x:^6}`  | Center align, width 6   | `f"{x:^6}"`  | `"  25  "`     |
# | `{x:,}`   | Thousand separator      | `f"{x:,}"`   | `1,000,000`    |
# | `{x:%}`   | Percentage              | `f"{x:%}"`   | `2500.000000%` |
