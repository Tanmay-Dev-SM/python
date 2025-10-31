# Python has three logical operators

# | Operator | Meaning                                    | Example              | Result  |
# | -------- | ------------------------------------------ | -------------------- | ------- |
# | `and`    | True if **both** conditions are True       | `(5 > 3 and 10 > 7)` | `True`  |
# | `or`     | True if **at least one** condition is True | `(5 > 3 or 10 < 7)`  | `True`  |
# | `not`    | Inverts the condition                      | `not (5 > 3)`        | `False` |

# Logical Operators precedence
# not > and > or

#But we have an short circuiting property in these operators
# Short-circuiting means that:

# or will stop evaluating as soon as it finds something True.

# and will stop evaluating as soon as it finds something False.

# hi = False
# low = True
# student = False

# if (hi or low) and not student:
#     print("Yes")

# Step-by-step With Short-Circuiting:

# Evaluate (hi or low)

# hi is False, so check low

# low is True → or returns True (short-circuits here) — doesn't need to evaluate anything more in the or

# not student → not False → True

# So now it's: True and True → result is True

# and sees both are True, so final result is True

# ✅ Short-circuiting applied at both steps:

# hi or low stops at low

# True and True requires both, but if any side were False, it would stop early

# Details:

# and
# Returns True only if both expressions are true.
x = 5
print(x > 2 and x < 10)  # True

# or
# Returns True if any one of the expressions is true.
x = 5
print(x < 2 or x < 10)  # True

# not
# Reverses the result: True becomes False, False becomes True.
x = 5
print(not(x < 10))  # False

# Operator Precedence:
# not → evaluated first
# and → evaluated next
# or → evaluated last

result = not False or False and True
# Step 1: not False → True
# Step 2: True or (False and True)
# Step 3: False and True → False
# Step 4: True or False → True
print(result)  # True

