# Right-Aligned Right-Angled Triangle Pattern

This Python script prints a **right-aligned right-angled triangle** using asterisks (`*`).

---

## What Is a Right-Aligned Triangle?

A **right-aligned right-angled triangle** is a pattern where the right angle is at the **bottom-right corner**, and stars are aligned to the right margin with leading spaces.

---

## How It Works

1. Prompts the user to enter the number of rows (`n`).  
2. Uses a `for` loop to iterate from `1` to `n`.  
3. In each iteration, prints `(n-i)` spaces followed by `i` asterisks (`*`).  

**Core Logic:**
```python
for i in range(1, n+1):
    print(" " * (n-i) + "*" * i)
```

---

## Example Output

```
Enter number of rows: 5
    *
   **
  ***
 ****
*****
```

---

## Features

- Beginner-friendly pattern printing.
- Demonstrates loops, string multiplication, and spacing in Python.
- Useful for practicing DSA pattern questions.

---

## How to Run

Save the file as `right_angle_triangle_right_aligned.py` and run it:

```bash
python right_angle_triangle_right_aligned.py
```