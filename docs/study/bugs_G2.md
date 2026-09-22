# Survey content — G2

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

The original `gcd` function had a logical error in its recursive call. In the original implementation, the recursive call was made with `gcd(a % b, b)`, which is correct for the Euclidean algorithm. However, there seems to be a misunderstanding or typo in the explanation provided, as it states the input parameters are "a: A nonnegative int" and "b: A nonnegative int," but the example given uses negative numbers (`gcd(35, -21)`), which would violate the precondition of the function.

Given this context, let's assume the intention was to handle both positive and negative integers correctly. The issue in the original code does not affect its functionality when dealing with nonnegative integers, but it might lead to incorrect results or errors when handling negative inputs.

To ensure the function works correctly for all valid integer inputs (both positive and negative), we can add a check at the beginning of the function to handle negative values by converting them to their absolute values. This ensures that the Euclidean algorithm is applied consistently regardless of whether the inputs are positive or negative.

Here is the repaired code:

```python
def gcd(a, b):
    # Ensure both inputs are nonnegative
    a = abs(a)
    b = abs(b)
    
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
```

### Explanation of Changes:

1. **Handling Negative Inputs**: Added `a = abs(a)` and `b = abs(b)` at the beginning of the function to convert both inputs to their absolute values. This ensures that the Euclidean algorithm is applied correctly even if the inputs are negative.

2. **Recursive Call**: The recursive call remains unchanged: `return gcd(b, a % b)`. This is because the Euclidean algorithm requires swapping the arguments if necessary, and the current implementation correctly handles this by always passing the smaller number second.

### Why the Repaired Version Should Work:

- **Correctness for All Integers**: By ensuring both inputs are nonnegative, the function now adheres to the precondition of the function and will produce correct results for any pair of integers (positive or negative).

- **Consistency**: The swap operation in the recursive call (`gcd(b, a % b)`) is consistent with the standard Euclidean algorithm, which ensures that the function converges to the GCD efficiently.

- **Robustness**: Adding the absolute value conversion makes the function more robust and versatile, allowing it to handle a wider range of inputs without causing errors or producing incorrect results.

In summary, the repaired code ensures that the GCD function works correctly for both positive and negative integers by adding a simple check to handle negative inputs and maintaining the integrity of the Euclidean algorithm.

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

### Analysis of Buggy Code

#### Behavior of Buggy Code
The buggy code is intended to flatten a nested list structure into a single list. However, it does not behave as expected. Let's walk through an example to understand its behavior:

```python
list(flatten([[1, [], [2, 3]], [[4]], 5]))
```

- The outermost element `[1, [], [2, 3]]` is processed:
  - `x = 1`: Since `1` is not a list, `yield flatten(1)` is called. This results in an infinite recursion because `flatten(1)` will call itself indefinitely since `1` is not iterable.
- The inner elements are skipped due to the infinite recursion.

#### Defect Identification
The primary defect in the buggy code is the incorrect usage of `yield flatten(x)`. When `x` is not a list, calling `yield flatten(x)` causes an infinite recursion because `flatten(x)` will call itself indefinitely since `x` is not iterable.

### Repair

#### Repaired Code
The repaired code corrects the issue by yielding `x` directly when `x` is not a list:

```python
def flatten(arr):
    for x in arr:
        if isinstance(x, list):
            for y in flatten(x):
                yield y
        else:
            yield x
```

#### Explanation of Repair
- **Line-by-Line Explanation**:
  - `for x in arr`: Iterates over each element `x` in the input list `arr`.
  - `if isinstance(x, list)`: Checks if `x` is a list.
    - If `x` is a list, it recursively calls `flatten(x)` and yields each element `y` produced by this recursive call.
    - If `x` is not a list, it simply yields `x`.

#### Why the Repaired Version Should Behave Correctly
- **Correct Handling of Non-List Elements**: By yielding `x` directly when `x` is not a list, the repaired code ensures that all non-list elements are included in the flattened output.
- **Avoiding Infinite Recursion**: The original bug caused infinite recursion when encountering non-list elements, which was fixed by removing the unnecessary recursive call to `flatten(x)` when `x` is not a list.

### Conclusion
The repaired code correctly flattens a nested list structure into a single list without causing infinite recursion or skipping any elements. It adheres to the specified behavior and preconditions, ensuring that the output matches the expected result.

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

### Bug

The buggy code has a logical error in the sequence of moves it generates for the Towers of Hanoi problem. Specifically, when moving the top disk from the `start` peg to the `helper` peg, the code should then move the top disk from the `helper` peg to the `end` peg. However, the current implementation incorrectly moves the disk from the `start` peg to the `helper` peg twice before moving it to the `end` peg.

### Fix

The fix involves changing the line `steps.append((start, helper))` to `steps.append((start, end))`. This ensures that the disk is moved directly from the `start` peg to the `end` peg in the correct sequence.

### Why it Works

By correcting the sequence of moves, the repaired code now accurately reflects the rules of the Towers of Hanoi puzzle. It correctly moves the top disk from the `start` peg to the `end` peg in each recursive call, ensuring that the puzzle is solved efficiently.

### Behavioral Impact

After the repair, the program will generate the correct sequence of moves to solve the Towers of Hanoi puzzle. Instead of making unnecessary moves, the program will now perform the minimum number of steps required to transfer all disks from the `start` peg to the `end` peg. This results in an optimized solution to the puzzle.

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

### What Was Wrong

The original `to_base` function had a logical error in how it constructed the final result string. Specifically, it was appending characters to the end of the `result` string instead of prepending them. This caused the digits to appear in reverse order.

### What Changed

In the repaired version, the line where the character is appended to the `result` string has been modified. Instead of using `result = result + alphabet[i]`, which appends the character to the end of the string, the code now uses `result = alphabet[i] + result`. This ensures that each new digit is added at the beginning of the string, maintaining the correct order.

### Why the Repaired Version Should Work

By changing the order of concatenation, the repaired version correctly builds the base-b representation of the number by prepending each digit as it is calculated. This results in the digits being in the correct order when the final string is returned. For example, converting the number 31 to base 16 should yield '1F', which is the expected output.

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

### Analysis of Buggy Code

#### How the Buggy Code Behaves
The buggy code is intended to solve the 0/1 Knapsack problem using dynamic programming. However, it contains a critical flaw that affects its correctness.

#### Identify the Defect
The main issue lies in the inner loop where the `memo` dictionary is updated. Specifically, the line:
```python
for j in range(1, capacity + 1):
```
This loop starts from 1 and goes up to `capacity`. This means that when `j` is less than the weight of the current item (`weight < j`), the condition inside the `if` statement will never be true because `j` will always be greater than or equal to the weight of the item. As a result, the optimal substructure property required for dynamic programming is violated, leading to incorrect results.

#### Describe the Repair
To fix this issue, we need to ensure that the inner loop starts from the capacity down to the weight of the current item. This way, we can properly update the `memo` dictionary based on the previous states.

The repaired code is as follows:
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

#### Explain Why the Repaired Version Should Behave Correctly
The repaired version ensures that the inner loop iterates from the current capacity down to the weight of the current item. This allows us to correctly update the `memo` dictionary by considering all possible combinations of items that fit within the remaining capacity.

By iterating in reverse order, we avoid overwriting values in the `memo` dictionary before they are needed, which was the primary issue in the original code. This ensures that the optimal substructure property holds, and the dynamic programming solution works correctly.

In summary, the repaired code addresses the core issue in the original implementation, ensuring that the 0/1 Knapsack problem is solved accurately.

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

### Bug
The buggy code is implementing the Bellman-Ford algorithm to find the shortest paths from a source node to all other nodes in a graph. However, there is a critical error in the update step where the weight of an edge `(u, v)` is being updated incorrectly. Specifically, the line `weight_by_edge[u, v] = min(weight_by_node[u] + weight, weight_by_node[v])` should update the weight of node `v`, not the edge `(u, v)`. This mistake leads to incorrect calculations of the shortest paths.

### Fix
The fix involves changing the line inside the nested loop that updates the weights. Instead of updating `weight_by_edge[u, v]`, we need to update `weight_by_node[v]`.

```python
weight_by_node[v] = min(weight_by_node[v], weight_by_node[u] + weight)
```

### Why it Works
By updating `weight_by_node[v]` instead of `weight_by_edge[u, v]`, the code correctly reflects the shortest path calculation according to the Bellman-Ford algorithm. Each iteration of the outer loop relaxes all edges, ensuring that the shortest path estimates are refined. The inner loop iterates over all edges, and for each edge `(u, v)`, it checks if the path from the source to `v` through `u` is shorter than the current known path to `v`. If it is, it updates the shortest path estimate for `v`.

### Behavioral Impact
After the repair, the function will now correctly compute the shortest paths from the source node to all other nodes in the graph. The output dictionary will accurately reflect the minimum distances from the source to each node, considering all possible paths, including those with negative weights (as long as there are no negative-weight cycles).

For example, given the same input as before:

```python
shortest_paths('A', {
    ('A', 'B'): 3,
    ('A', 'C'): 3,
    ('A', 'F'): 5,
    ('C', 'B'): -2,
    ('C', 'D'): 7,
    ('C', 'E'): 4,
    ('D', 'E'): -5,
    ('E', 'F'): -1
})
```

The repaired code will produce the correct output:

```python
{'A': 0, 'C': 3, 'B': 1, 'E': 5, 'D': 10, 'F': 4}
```

This output indicates that the shortest path from node 'A' to node 'B' is 1, which is indeed the case when considering the path 'A -> C -> B' with a total weight of 3 + (-2) = 1.

---
