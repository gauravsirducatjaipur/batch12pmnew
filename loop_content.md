
# Python Loops – Complete Notes

# 1. Introduction to Loops

A loop is used to execute a block of code repeatedly until a condition becomes false or all items of a sequence have been processed.

### Why Loops?
- Avoid writing the same code repeatedly.
- Automate repetitive tasks.
- Process collections of data.
- Generate tables, patterns, and sequences.

### Types of Loops in Python
1. `while` Loop – Repeats code as long as a condition is True.
2. `for` Loop – Iterates over items of an iterable object.

---

# 2. while Loop

The `while` loop executes a block of code repeatedly as long as its condition is True.

### Syntax

```python
while condition:
    statements
```

### Example 1: Print Numbers

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

### Output

```text
1
2
3
4
5
```

### Working
1. Check the condition `i <= 5`.
2. If True, execute the loop body.
3. Increment `i`.
4. Check the condition again.
5. When False, terminate the loop.

---

# 3. for Loop

The `for` loop is used to iterate over the items of an iterable such as a string, list, tuple, set, dictionary, or range.

### Syntax

```python
for variable in iterable:
    statements
```

### Example

```python
for i in [10, 20, 30, 40, 50]:
    print(i)
```

### Output

```text
10
20
30
40
50
```

### Working
- Fetches one item from the iterable.
- Assigns it to the loop variable.
- Executes the loop body.
- Moves to the next item.
- Stops when no items remain.

---

# 4. range() Function

The `range()` function generates a sequence of integers. It is commonly used with `for` loops.

## A. range(stop)

Starts from `0` and stops before `stop`.

### Syntax

```python
range(stop)
```

### Example

```python
for i in range(5):
    print(i)
```

### Output

```text
0
1
2
3
4
```

---

## B. range(start, stop)

Starts from `start` and stops before `stop`.

### Syntax

```python
range(start, stop)
```

### Example

```python
for i in range(2, 7):
    print(i)
```

### Output

```text
2
3
4
5
6
```

---

## C. range(start, stop, step)

`step` specifies the difference between consecutive numbers.

### Syntax

```python
range(start, stop, step)
```

### Example 1: Increment by 2

```python
for i in range(2, 11, 2):
    print(i)
```

### Output

```text
2
4
6
8
10
```

### Example 2: Decrement by 1

```python
for i in range(10, 0, -1):
    print(i)
```

### Output

```text
10
9
8
7
6
5
4
3
2
1
```

### Important Points
- `start` is included.
- `stop` is excluded.
- `step` cannot be zero.
- Negative step is used for reverse iteration.

---

# 5. Nested Loops

A loop inside another loop is called a nested loop.

### Syntax

```python
for i in iterable:
    for j in iterable:
        statements
```

### Example

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
```

### Output

```text
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```

### Working
- The outer loop executes once.
- The inner loop completes all its iterations.
- Then the outer loop moves to its next iteration.
- The inner loop starts again.

---

# 6. Iteration over Strings, Lists and Range

## A. Iteration over String

A string contains characters that can be accessed one by one.

```python
name = "Python"

for ch in name:
    print(ch)
```

### Output

```text
P
y
t
h
o
n
```

---

## B. Iteration over List

```python
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    print(num)
```

### Output

```text
10
20
30
40
50
```

---

## C. Iteration over Range

```python
for num in range(1, 6):
    print(num)
```

### Output

```text
1
2
3
4
5
```

---

# PRACTICAL PROGRAMS – LOOPS

# 7. Multiplication Table

Print the multiplication table of a given number.

```python
num = int(input("Enter number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
```

### Example Output

```text
Enter number: 5

5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50
```

---

# 8. Factorial

Factorial is the product of all positive integers from 1 to a given number.

Mathematically:

`5! = 5 × 4 × 3 × 2 × 1 = 120`

Also:

`0! = 1`

### Program

```python
num = int(input("Enter number: "))

fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)
```

### Output

```text
Enter number: 5
Factorial: 120
```

---

# 9. Sum of Natural Numbers

Calculate the sum of natural numbers from 1 to n.

### Formula

`Sum = 1 + 2 + 3 + ... + n`

### Program

```python
n = int(input("Enter number: "))

total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)
```

### Output

```text
Enter number: 10
Sum: 55
```

---

# 10. Fibonacci Series

In the Fibonacci series, each number is the sum of the previous two numbers.

### Series

`0, 1, 1, 2, 3, 5, 8, 13, 21, ...`

### Program

```python
n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")

    a, b = b, a + b
```

### Output

```text
Enter number of terms: 8
0 1 1 2 3 5 8 13
```

---

# 11. Star Patterns

## A. Right Triangle

```python
for i in range(1, 6):
    print("*" * i)
```

### Output

```text
*
**
***
****
*****
```

---

## B. Inverted Triangle

```python
for i in range(5, 0, -1):
    print("*" * i)
```

### Output

```text
*****
****
***
**
*
```

---

## C. Pyramid

```python
for i in range(1, 6):
    print(" " * (5 - i) + "*" * (2 * i - 1))
```

### Output

```text
    *
   ***
  *****
 *******
*********
```

---

## D. Square Pattern

```python
for i in range(5):
    print("*" * 5)
```

### Output

```text
*****
*****
*****
*****
*****
```

---

# 12. Number Patterns

## A. Increasing Number Pattern

```python
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
```

### Output

```text
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
```

---

## B. Repeated Number Pattern

```python
for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()
```

### Output

```text
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
```

---

## C. Continuous Number Pattern

```python
num = 1

for i in range(1, 6):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()
```

### Output

```text
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15
```

---

# 13. break Statement

The `break` statement immediately terminates the nearest enclosing loop.

### Syntax

```python
break
```

### Example

```python
for i in range(1, 11):
    if i == 5:
        break
    print(i)
```

### Output

```text
1
2
3
4
```

### Working
When `i` becomes 5, `break` terminates the loop immediately. The remaining iterations are skipped.

---

# 14. continue Statement

The `continue` statement skips the remaining statements of the current iteration and moves to the next iteration.

### Syntax

```python
continue
```

### Example

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

### Output

```text
1
2
4
5
```

### Working
When `i` becomes 3, `print()` is skipped. The loop continues with 4.

---

# 15. pass Statement

The `pass` statement is a placeholder. It does nothing when executed.

It is used when Python requires a statement but we do not want to write the actual code yet.

### Syntax

```python
pass
```

### Example

```python
for i in range(1, 6):
    if i == 3:
        pass
    print(i)
```

### Output

```text
1
2
3
4
5
```

### Example: Empty Loop

```python
for i in range(5):
    pass
```

Useful during development when a block will be implemented later.

---

# 16. Nested Loop Control

When `break` or `continue` is used inside a nested loop, it affects only the nearest enclosing loop.

## A. break in Inner Loop

```python
for i in range(1, 4):
    for j in range(1, 6):
        if j == 3:
            break
        print(i, j)
```

### Output

```text
1 1
1 2
2 1
2 2
3 1
3 2
```

### Explanation
- When `j == 3`, the inner loop terminates.
- The outer loop continues with its next iteration.
- The inner loop starts again for the new value of `i`.

---

## B. continue in Inner Loop

```python
for i in range(1, 4):
    for j in range(1, 5):
        if j == 3:
            continue
        print(i, j)
```

### Output

```text
1 1
1 2
1 4
2 1
2 2
2 4
3 1
3 2
3 4
```

### Explanation
Whenever `j == 3`, only that inner-loop iteration is skipped.

---

# 17. Infinite Loops

An infinite loop is a loop that continues forever because its termination condition never becomes False or it never reaches a termination statement.

## A. Infinite while Loop

```python
while True:
    print("Hello")
```

This program continues printing `Hello` until it is manually stopped or terminated.

## B. Infinite Loop with break

```python
while True:
    num = int(input("Enter 0 to exit: "))

    if num == 0:
        break

    print("You entered:", num)
```

### Working
- The loop keeps asking for input.
- If the user enters 0, `break` terminates the loop.
- Otherwise, the input is displayed and the loop repeats.

---

# 18. Loop-Based Problem Solving

Loops are used to solve problems involving repeated calculations, digit processing, searching, counting, and validation.

Common problem-solving steps:

1. Identify the input.
2. Identify the required output.
3. Decide what should repeat.
4. Initialize required variables.
5. Write the loop condition or iterable.
6. Update variables during each iteration.
7. Terminate correctly.
8. Test with different inputs.

---

# PRACTICAL PROGRAMS – LOOP CONTROL & LOGIC

# 19. Prime Number

A prime number is a number greater than 1 that is divisible only by 1 and itself.

Examples: `2, 3, 5, 7, 11, 13`

### Program

```python
num = int(input("Enter number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
else:
    print("Not Prime")
```

### Output 1

```text
Enter number: 7
Prime
```

### Output 2

```text
Enter number: 8
Not Prime
```

### Important
The `else` here belongs to the `for` loop, not the `if`.

A `for-else` executes its `else` block when the loop finishes normally without executing `break`.

---

# 20. Palindrome Number

A palindrome number reads the same forward and backward.

Examples:

`121, 1331, 12321`

### Program

```python
num = int(input("Enter number: "))

original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

if original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")
```

### Output

```text
Enter number: 121
Palindrome
```

### Logic
- `% 10` extracts the last digit.
- `reverse * 10 + digit` adds the digit to the reversed number.
- `// 10` removes the last digit from the original number.

---

# 21. Armstrong Number

An Armstrong number is a number equal to the sum of its digits raised to the power of the total number of digits.

### Example

`153`

It contains 3 digits:

`1³ + 5³ + 3³ = 1 + 125 + 27 = 153`

Therefore, 153 is an Armstrong number.

### Program

```python
num = int(input("Enter number: "))

original = num
digits = len(str(num))
total = 0

while num > 0:
    digit = num % 10
    total += digit ** digits
    num //= 10

if total == original:
    print("Armstrong")
else:
    print("Not Armstrong")
```

### Output

```text
Enter number: 153
Armstrong
```

### Examples of Armstrong Numbers

```text
0
1
153
370
371
407
1634
8208
9474
```

---

# 22. Number Guessing Game

The computer selects a secret number. The user tries to guess it.

### Program

```python
import random

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Guess number (1-100): "))
    attempts += 1

    if guess == secret:
        print("Correct Guess!")
        print("Attempts:", attempts)
        break

    elif guess < secret:
        print("Too Low")

    else:
        print("Too High")
```

### Sample Output

```text
Guess number (1-100): 30
Too Low

Guess number (1-100): 70
Too High

Guess number (1-100): 50
Too Low

Guess number (1-100): 60
Correct Guess!
Attempts: 4
```

### Concepts Used
- `while True` – keeps the game running.
- `random.randint()` – generates a random integer.
- `if-elif-else` – checks the guess.
- `break` – terminates the game.
- `attempts` – counts the number of guesses.

---

# 23. Quick Difference: break, continue and pass

| Statement | Purpose | Effect |
|---|---|---|
| `break` | Stop the loop | Exits the nearest loop |
| `continue` | Skip current iteration | Moves to the next iteration |
| `pass` | Do nothing | Execution continues normally |

---

# 24. Quick Revision

| Topic | Use |
|---|---|
| `while` | Repeat while a condition is True |
| `for` | Iterate over an iterable |
| `range()` | Generate a sequence of integers |
| Nested Loop | Loop inside another loop |
| `break` | Terminate a loop |
| `continue` | Skip the current iteration |
| `pass` | Empty placeholder statement |
| Infinite Loop | Repeated execution without normal termination |
| `for-else` | Executes else when loop ends without break |
| `while-else` | Executes else when loop ends without break |

---

# 25. Practice Questions

## Basic Level
1. Print numbers from 1 to 100.
2. Print numbers from 100 to 1.
3. Print all even numbers from 1 to 50.
4. Print all odd numbers from 1 to 50.
5. Print the multiplication table of 7.
6. Find the sum of numbers from 1 to 100.
7. Find the sum of all even numbers from 1 to n.
8. Count how many numbers are divisible by 5 from 1 to 100.
9. Print every character of a string on a new line.
10. Find the length of a string using a loop.

## Intermediate Level
11. Calculate factorial using `while`.
12. Print Fibonacci series up to n terms.
13. Count the digits of a number.
14. Calculate the sum of digits of a number.
15. Reverse a number.
16. Find the largest digit in a number.
17. Find the smallest digit in a number.
18. Check whether a number is palindrome.
19. Check whether a number is Armstrong.
20. Check whether a number is prime.

## Pattern Level
21. Print a square star pattern.
22. Print a right-angle triangle.
23. Print an inverted triangle.
24. Print a pyramid.
25. Print a diamond pattern.
26. Print an increasing number pattern.
27. Print a decreasing number pattern.
28. Print a repeated-number pattern.
29. Print a continuous-number triangle.
30. Print Floyd's triangle.

## Loop Control Level
31. Print numbers from 1 to 100 but skip multiples of 5.
32. Print numbers from 1 to 100 and stop at 75.
33. Keep accepting numbers until the user enters 0.
34. Keep accepting positive numbers until a negative number is entered.
35. Create a menu-driven calculator using an infinite loop.
36. Create a login system with a maximum of 3 attempts.
37. Create a number guessing game with limited attempts.
38. Print only prime numbers from 1 to 100.
39. Print all Armstrong numbers between 1 and 1000.
40. Print all palindrome numbers between 1 and 1000.

---
# End of Python Loops Notes
