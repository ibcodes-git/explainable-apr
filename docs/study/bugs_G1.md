# Survey content — G1

## Example 1 of 6

**Buggy code:**

```python
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(a % b, b)


"""
Input:
    a: A nonnegative int
    b: A nonnegative int


Greatest Common Divisor

Precondition:
    isinstance(a, int) and isinstance(b, int)

Output:
    The greatest int that divides evenly into a and b

Example:
    >>> gcd(35, 21)
    7

"""
```

**Repaired code:**

```python
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
```

**Explanation:**

### Bug
The buggy code implements the Euclidean algorithm for finding the Greatest Common Divisor (GCD), but there is a logical error in the recursive call. Specifically, the function should always pass `b` as the first argument and `a % b` as the second argument. However, the current implementation passes `a % b` as the first argument and `b` as the second argument, which is incorrect.

### Fix
The fix involves swapping the arguments in the recursive call so that `b` remains the first argument and `a % b` becomes the second argument.

```python
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
```

### Why it works
By swapping the arguments in the recursive call, the function correctly follows the Euclidean algorithm. The Euclidean algorithm states that the GCD of two numbers `a` and `b` (where `a >= b`) is the same as the GCD of `b` and `a % b`. By ensuring that `b` is always the first argument, the function maintains this property throughout the recursion, leading to the correct computation of the GCD.

### Behavioral Impact
Before the repair, calling `gcd(35, 21)` would result in an infinite recursion because the base case (`b == 0`) would never be reached due to the incorrect order of arguments. After the repair, the function will correctly compute the GCD, so `gcd(35, 21)` will now return `7`, as expected.

---

## Example 2 of 6

**Buggy code:**

```python
def flatten(arr):
    for x in arr:
        if isinstance(x, list):
            for y in flatten(x):
                yield y
        else:
            yield flatten(x)



"""
Flatten

Flattens a nested list data structure into a single list.


Input:
    arr: A list

Precondition:
    The input has no list containment cycles

Output:
    A generator for the input's non-list objects

Example:
    >>> list(flatten([[1, [], [2, 3]], [[4]], 5]))
    [1, 2, 3, 4, 5]
"""
```

**Repaired code:**

```python
def flatten(arr):
    for x in arr:
        if isinstance(x, list):
            for y in flatten(x):
                yield y
        else:
            yield x
```

**Explanation:**

The original `flatten` function had a logical error in its implementation. Specifically, when encountering a non-list element, it incorrectly called `yield flatten(x)`, which would attempt to yield another generator instead of yielding the actual value.

### What Was Wrong?
- **Incorrect Yielding**: When `x` is not a list, the function incorrectly yields `flatten(x)` instead of simply yielding `x`. This results in a generator being yielded rather than the actual value.

### What Changed?
- **Fixed Yield Statement**: The change involves modifying the line where the function yields a non-list element. Instead of calling `yield flatten(x)`, it now correctly yields `x`.

### Why the Repaired Version Should Work?
- **Correct Value Yielding**: By directly yielding `x` when `x` is not a list, the function ensures that each non-list element is returned as part of the flattened output.
- **Proper Recursive Handling**: The recursive call `for y in flatten(x):` remains unchanged, ensuring that nested lists are properly flattened.

### Example Walkthrough
Consider the example provided:
```python
list(flatten([[1, [], [2, 3]], [[4]], 5]))
```

- **Original Behavior**:
  - `[1, [], [2, 3]]` is processed:
    - `1` is not a list, so `yield flatten([[]])` is called (which is incorrect).
  - `[[4]]` is processed:
    - `[4]` is not a list, so `yield flatten([])` is called (which is also incorrect).
  - `5` is not a list, so `yield flatten(5)` is called (which is incorrect).

- **Repaired Behavior**:
  - `[1, [], [2, 3]]` is processed:
    - `1` is not a list, so `yield 1` is correct.
  - `[[4]]` is processed:
    - `[4]` is not a list, so `yield 4` is correct.
  - `5` is not a list, so `yield 5` is correct.

Thus, the repaired version correctly flattens the nested list structure into a single list without any unnecessary generators.

---

## Example 3 of 6

**Buggy code:**

```python
def hanoi(height, start=1, end=3):
    steps = []
    if height > 0:
        helper = ({1, 2, 3} - {start} - {end}).pop()
        steps.extend(hanoi(height - 1, start, helper))
        steps.append((start, helper))
        steps.extend(hanoi(height - 1, helper, end))

    return steps


"""
Towers of Hanoi
hanoi


An algorithm for solving the Towers of Hanoi puzzle.  Three pegs exist, with a stack of differently-sized
disks beginning on one peg, ordered from smallest on top to largest on bottom.  The goal is to move the
entire stack to a different peg via a series of steps.  Each step must move a single disk from one peg to
another. At no point may a disk be placed on top of another smaller disk.

Input:
    height: The height of the initial stack of disks.
    start: The numbered peg where the initial stack resides.
    end: The numbered peg which the stack must be moved onto.

Preconditions:
    height >= 0
    start in (1, 2, 3)
    end in (1, 2, 3)

Output:
    An ordered list of pairs (a, b) representing the shortest series of steps (each step moving
    the top disk from peg a to peg b) that solves the puzzle.
"""
```

**Repaired code:**

```python
def hanoi(height, start=1, end=3):
    steps = []
    if height > 0:
        helper = ({1, 2, 3} - {start} - {end}).pop()
        steps.extend(hanoi(height - 1, start, helper))
        steps.append((start, end))
        steps.extend(hanoi(height - 1, helper, end))

    return steps
```

**Explanation:**

### Analysis of Buggy Code

#### Behavior of Buggy Code
The `hanoi` function is intended to solve the Towers of Hanoi problem, but it contains a logical error. When the function attempts to move the top disk from the `start` peg to the `helper` peg, it incorrectly appends `(start, helper)` to the `steps` list instead of `(start, end)`.

#### Defect Identification
The defect lies in this line of code:
```python
steps.append((start, helper))
```
This line should append `(start, end)` to correctly represent the move of the top disk from the `start` peg to the `end` peg.

#### Repair Description
To fix the defect, we need to change the line mentioned above to:
```python
steps.append((start, end))
```

#### Why the Repaired Version Should Behave Correctly
- **Correct Move Representation**: By appending `(start, end)`, we accurately represent the move of the top disk from the `start` peg to the `end` peg, which is the correct action at each recursive call.
- **Recursive Calls**: The recursive calls to `hanoi` remain unchanged, ensuring that the subproblems are solved correctly.
- **Base Case**: The base case (`height > 0`) remains intact, ensuring that the recursion terminates when there are no more disks to move.

### Summary
The original `hanoi` function had a bug where it incorrectly appended `(start, helper)` instead of `(start, end)` when moving the top disk. This was fixed by changing the line to `steps.append((start, end))`. The repaired version now correctly represents the moves required to solve the Towers of Hanoi puzzle.

---

## Example 4 of 6

**Buggy code:**

```python
import string
def to_base(num, b):
    result = ''
    alphabet = string.digits + string.ascii_uppercase
    while num > 0:
        i = num % b
        num = num // b
        result = result + alphabet[i]
    return result



"""
Integer Base Conversion
base-conversion


Input:
    num: A base-10 integer to convert.
    b: The target base to convert it to.

Precondition:
    num > 0, 2 <= b <= 36.

Output:
    A string representing the value of num in base b.

Example:
    >>> to_base(31, 16)
    '1F'
"""
```

**Repaired code:**

```python
import string
def to_base(num, b):
    result = ''
    alphabet = string.digits + string.ascii_uppercase
    while num > 0:
        i = num % b
        num = num // b
        result = alphabet[i] + result
    return result
```

**Explanation:**

### Bug

The buggy code has a logical error in the way it constructs the final result string. Specifically, the line `result = result + alphabet[i]` is appending each new digit to the end of the result string, which results in the digits being reversed compared to their correct order.

### Fix

The fix involves changing the line `result = result + alphabet[i]` to `result = alphabet[i] + result`. This ensures that each new digit is prepended to the existing result string, maintaining the correct order of digits.

### Why it Works

By prepending each new digit to the result string instead of appending it, the function correctly builds the number in the target base from least significant digit to most significant digit. This aligns with the standard method for converting numbers to different bases.

### Behavioral Impact

After the repair, the function will now produce the correct base-b representation of the input number. For example, calling `to_base(31, 16)` will correctly return `'1F'`, as expected. Previously, this call would have returned `'F1'`, which is incorrect.

---

## Example 5 of 6

**Buggy code:**

```python
def knapsack(capacity, items):
    from collections import defaultdict
    memo = defaultdict(int)

    for i in range(1, len(items) + 1):
        weight, value = items[i - 1]

        for j in range(1, capacity + 1):
            memo[i, j] = memo[i - 1, j]

            if weight < j:
                memo[i, j] = max(
                    memo[i, j],
                    value + memo[i - 1, j - weight]
                )

    return memo[len(items), capacity]

"""
Knapsack
knapsack

You have a knapsack that can hold a maximum weight. You are given a selection of items, each with a weight and a value. You may
choose to take or leave each item, but you must choose items whose total weight does not exceed the capacity of your knapsack.

Input:
    capacity: Max weight the knapsack can hold, an int
    items: The items to choose from, a list of (weight, value) pairs

Output:
    The maximum total value of any combination of items that the knapsack can hold

Example:
    >>> knapsack(100, [(60, 10), (50, 8), (20, 4), (20, 4), (8, 3), (3, 2)])
    19
"""
```

**Repaired code:**

```python
def knapsack(capacity, items):
    from collections import defaultdict
    memo = defaultdict(int)

    for i in range(1, len(items) + 1):
        weight, value = items[i - 1]

        for j in range(capacity, weight - 1, -1):
            memo[j] = max(memo[j], memo[j - weight] + value)

    return memo[capacity]
```

**Explanation:**

### What Was Wrong?

The original `knapsack` function had a few issues:

1. **Incorrect Memoization Key**: In the nested loop, the memoization key `(i, j)` was used incorrectly. It should only depend on the current item index `i` and the remaining capacity `j`, not both `i` and `j`.

2. **Range Error**: The inner loop iterated over `range(1, capacity + 1)`. This is incorrect because it starts from 1 instead of 0, which means the first item's weight is never considered correctly.

3. **Unnecessary Indexing**: The outer loop iterates over `range(1, len(items) + 1)`, but it should iterate over `range(len(items))` since Python lists are zero-indexed.

### What Changed?

1. **Corrected Memoization Key**: The memoization key now correctly depends only on the remaining capacity `j`.

2. **Fixed Range for Inner Loop**: The inner loop now iterates over `range(capacity, weight - 1, -1)`. This ensures that we consider all possible capacities down to the item's weight.

3. **Simplified Outer Loop**: The outer loop now iterates over `range(len(items))` to correctly handle zero-indexing.

### Why the Repaired Version Should Work?

The repaired version addresses the issues identified above:

- **Memoization Key**: By using `memo[j]`, we ensure that we are always considering the best value for the current capacity without including the current item.

- **Correct Range for Inner Loop**: By iterating backwards (`range(capacity, weight - 1, -1)`), we avoid overwriting values that are yet to be computed, ensuring that each item's inclusion is considered correctly.

- **Simplified Outer Loop**: By iterating over `range(len(items))`, we simplify the logic and make it easier to understand.

With these changes, the function correctly implements the dynamic programming solution for the knapsack problem, ensuring that it returns the maximum total value of any combination of items that the knapsack can hold without exceeding its capacity.

---

## Example 6 of 6

**Buggy code:**

```python
def shortest_paths(source, weight_by_edge):
    weight_by_node = {
        v: float('inf') for u, v in weight_by_edge
    }
    weight_by_node[source] = 0

    for i in range(len(weight_by_node) - 1):
        for (u, v), weight in weight_by_edge.items():
            weight_by_edge[u, v] = min(
                weight_by_node[u] + weight,
                weight_by_node[v]
            )

    return weight_by_node


"""
Minimum-Weight Paths
bellman-ford

Bellman-Ford algorithm implementation

Given a directed graph that may contain negative edges (as long as there are no negative-weight cycles), efficiently calculates the minimum path weights from a source node to every other node in the graph.

Input:
    source: A node id
    weight_by_edge: A dict containing edge weights keyed by an ordered pair of node ids

Precondition:
    The input graph contains no negative-weight cycles

Output:
   A dict mapping each node id to the minimum weight of a path from the source node to that node

Example:
    >>> shortest_paths('A', {
        ('A', 'B'): 3,
        ('A', 'C'): 3,
        ('A', 'F'): 5,
        ('C', 'B'): -2,
        ('C', 'D'): 7,
        ('C', 'E'): 4,
        ('D', 'E'): -5,
        ('E', 'F'): -1
    })
    {'A': 0, 'C': 3, 'B': 1, 'E': 5, 'D': 10, 'F': 4}
"""
```

**Repaired code:**

```python
def shortest_paths(source, weight_by_edge):
    weight_by_node = {
        v: float('inf') for u, v in weight_by_edge
    }
    weight_by_node[source] = 0

    for _ in range(len(weight_by_node) - 1):
        for (u, v), weight in weight_by_edge.items():
            weight_by_node[v] = min(
                weight_by_node[v],
                weight_by_node[u] + weight
            )

    return weight_by_node
```

**Explanation:**

### Analysis of Buggy Code

#### Behavior of Buggy Code
The `shortest_paths` function is intended to implement the Bellman-Ford algorithm to find the shortest paths from a source node to all other nodes in a weighted graph. However, it does not correctly update the distances using the Bellman-Ford relaxation step.

#### Defect Identification
The main issue lies in the inner loop where the distance updates are performed. Specifically, the line:
```python
weight_by_edge[u, v] = min(
    weight_by_node[u] + weight,
    weight_by_node[v]
)
```
This line incorrectly attempts to update the weight of the edge `(u, v)` instead of updating the distance to node `v`. This is because `weight_by_edge[u, v]` is not used anywhere else in the function, and the intention seems to be to update the distance to node `v`.

#### Repair
To fix this, we need to change the line to update the distance to node `v` directly:
```python
weight_by_node[v] = min(
    weight_by_node[v],
    weight_by_node[u] + weight
)
```

#### Explanation of Repaired Version
The repaired version correctly implements the Bellman-Ford relaxation step. For each edge `(u, v)` with weight `weight`, it updates the distance to node `v` if the path through node `u` is shorter than the current known distance to node `v`.

#### Why the Repaired Version Should Behave Correctly
The repaired version adheres to the Bellman-Ford algorithm's core principle, which involves iteratively relaxing all edges up to `|V| - 1` times to ensure that all shortest paths are found. By correctly updating the distance to node `v` in each iteration, the algorithm ensures that the final distances represent the shortest paths from the source node to all other nodes in the graph.

### Conclusion
The original code had a logical error in the inner loop where it attempted to update the weight of the edge `(u, v)` instead of the distance to node `v`. The repair involved changing this line to correctly update the distance to node `v`. This repair ensures that the function correctly implements the Bellman-Ford algorithm and produces the correct shortest path distances.

---
