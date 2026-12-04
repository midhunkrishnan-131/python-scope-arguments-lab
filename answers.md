# Scope and Arguments - Predictions and Explanations

## 1. List mutation

Code:
```python
def f(lst):
    lst.append(4)

a = [1, 2, 3]
f(a)
print(a)
```

Prediction:
```text
[1, 2, 3, 4]
```

Explanation:
`lst` and `a` refer to the same list object. `append()` mutates that existing list, so the change is visible through `a`.

## 2. Rebinding a parameter

Code:
```python
def g(lst):
    lst = [9, 9]

b = [1, 2, 3]
g(b)
print(b)
```

Prediction:
```text
[1, 2, 3]
```

Explanation:
Inside `g`, `lst = [9, 9]` only rebinds the local parameter to a new list. It does not change the original list referenced by `b`.

## 3. Local variable versus global variable

Code:
```python
count = 0

def inc():
    count += 1

inc()
```

Prediction:
```text
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

Why:
Because `count += 1` assigns to `count`, Python treats `count` as a local variable inside `inc()`. The function tries to read that local variable before it has a value.

Fix 1 - use `global`:
```python
count = 0

def inc():
    global count
    count += 1

inc()
print(count)
```

Fix 2 - avoid global state and return the new value:
```python
count = 0

def inc(count):
    return count + 1

count = inc(count)
print(count)
```

The second approach is generally easier to reason about because the function receives and returns its state explicitly.

## 4. Mutable default argument

Code:
```python
def add(x, target=[]):
    target.append(x)
    return target

print(add(1))
print(add(2))
```

Prediction:
```text
[1]
[1, 2]
```

Explanation:
The default list is created once, when the function is defined, not every time the function is called. Both calls therefore use the same list.

Safer version:
```python
def add(x, target=None):
    if target is None:
        target = []

    target.append(x)
    return target
```

---

# Why use `with` instead of calling `close()` yourself?

`with open(...)` uses a context manager that automatically closes the file when the block finishes, even if an exception occurs. This makes resource cleanup safer and prevents files from accidentally being left open.

# What is the difference between ValueError and TypeError?

`TypeError` means an operation received a value of an inappropriate type.

Example:
```python
"5" + 2
```

This raises `TypeError` because a string and an integer cannot be added together.

`ValueError` means the type is acceptable, but the actual value is invalid for that operation.

Example:
```python
int("hello")
```

This raises `ValueError` because `"hello"` is a string that cannot be converted to an integer.

Simple rule:
- TypeError = wrong type
- ValueError = right type, wrong value
