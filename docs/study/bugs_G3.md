# Survey content — G3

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

### Analysis of Buggy Code

#### Behavior of Buggy Code
The buggy code is intended to compute the Greatest Common Divisor (GCD) of two nonnegative integers `a` and `b`. However, there is a logical error in the implementation.

#### Defect Identification
The defect lies in the recursive call within the `else` block. The current implementation has the following line:
```python
return gcd(a % b, b)
```
This line incorrectly swaps the arguments `a` and `b` in each recursive call. The correct order should be:
```python
return gcd(b, a % b)
```

#### Repair
To fix the bug, we need to swap the arguments `a` and `b` in the recursive call so that the smaller number always comes first. This ensures that the algorithm progresses towards the base case (`b == 0`) correctly.

Here is the repaired code:
```python
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
```

#### Explanation of Repaired Version
The repaired version maintains the same logic as the original but with the correct argument swapping in the recursive call. This ensures that the GCD calculation proceeds correctly.

- **Base Case**: When `b == 0`, the function returns `a`, which is the GCD.
- **Recursive Case**: The function calls itself with `gcd(b, a % b)`, ensuring that `b` is always the smaller number. This is crucial because the Euclidean algorithm relies on this property to reduce the problem size at each step.

By making this change, the repaired code will now correctly compute the GCD for any pair of nonnegative integers `a` and `b`.

### Conclusion
The original code had a logical error in the recursive call where the arguments were swapped. By correcting this swap, the repaired code ensures that the Euclidean algorithm functions properly, leading to the correct computation of the GCD.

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

### Bug

The buggy code contains a logical error where it attempts to recursively call `flatten` on non-list items, which leads to infinite recursion. Specifically, when `x` is not a list, the line `yield flatten(x)` causes a recursive call to `flatten`, but since `x` is not a list, this results in an infinite loop of recursive calls.

### Fix

The fix involves changing the line `yield flatten(x)` to `yield x`. This ensures that when `x` is not a list, it is yielded directly instead of being passed through another recursive call to `flatten`.

### Why it Works

By modifying `yield flatten(x)` to `yield x`, we ensure that only list elements are further flattened, while non-list elements are yielded immediately. This prevents the infinite recursion caused by calling `flatten` on non-list items.

### Behavioral Impact

After the repair, the program will correctly flatten a nested list structure without causing an infinite recursion. The output will match the expected result as described in the docstring. For example, running `list(flatten([[1, [], [2, 3]], [[4]], 5]))` will now produce `[1, 2, 3, 4, 5]` as intended.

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

### What Was Wrong

The original `hanoi` function had a logical error in its implementation. Specifically, when moving the top disk from the `start` peg to the `helper` peg, it incorrectly appended `(start, helper)` instead of `(start, end)`. This mistake led to incorrect sequences of moves, as the function did not correctly place the disk on the target peg (`end`).

### What Changed

In the repaired version, the line `steps.append((start, helper))` has been corrected to `steps.append((start, end))`. This change ensures that each move correctly transfers the top disk from the `start` peg to the `end` peg.

### Why the Repaired Version Should Work

The repaired version now correctly implements the Tower of Hanoi algorithm. Here’s how it works:

1. **Base Case**: If the height of the stack (`height`) is 0, the function returns an empty list since there are no disks to move.
   
2. **Recursive Case**:
   - It selects a helper peg using the set difference `{1, 2, 3} - {start} - {end}` to ensure it's neither the `start` nor the `end` peg.
   - It recursively moves `height-1` disks from the `start` peg to the helper peg.
   - It then moves the largest disk directly from the `start` peg to the `end` peg.
   - Finally, it recursively moves the `height-1` disks from the helper peg to the `end` peg.

By correcting the move from `(start, helper)` to `(start, end)`, the function now accurately follows the rules of the Tower of Hanoi puzzle, ensuring that all disks are moved from the `start` peg to the `end` peg in the minimum number of moves.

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

### Analysis of Buggy Code

#### Behavior of Buggy Code
The function `to_base` is intended to convert a given non-negative integer (`num`) into its representation in a specified base (`b`). However, there is a critical issue with the way the result string is being constructed.

In Python, string concatenation using the `+` operator is generally efficient, but when used inside a loop like this, it can lead to performance issues because strings are immutable. Each concatenation operation creates a new string, which can become expensive as the length of the result grows.

Additionally, the current implementation does not handle the case where `num` is zero or if `b` is outside the allowed range (2 to 36).

#### Defect Identification
The primary defect in the buggy code is the order in which characters are appended to the `result` string. Specifically, the line:
```python
result = result + alphabet[i]
```
appends each character to the end of the string, which is correct for building the final result. However, the problem lies elsewhere.

The main issue is that the function does not handle the edge cases properly and lacks robustness. Additionally, the use of string concatenation inside a loop can be inefficient.

#### Repair Description
To fix these issues, we need to address the following points:
1. Ensure the function handles edge cases such as `num == 0`.
2. Improve the efficiency of string construction.
3. Ensure the function adheres to the precondition constraints.

Here is the repaired code:
```python
import string

def to_base(num, b):
    if num == 0:
        return '0'
    
    if not (2 <= b <= 36):
        raise ValueError("Base must be between 2 and 36")
    
    result = []
    alphabet = string.digits + string.ascii_uppercase
    
    while num > 0:
        i = num % b
        num = num // b
        result.append(alphabet[i])
    
    return ''.join(result[::-1])
```

#### Explanation of Repaired Version
1. **Edge Case Handling**: Added a check at the beginning to return `'0'` immediately if `num` is zero. This prevents unnecessary processing and ensures the function returns the correct result for this special case.
   
2. **Efficiency Improvement**: Replaced the mutable string `result` with a list `result`. Appending elements to a list is more efficient than concatenating strings in a loop. After the loop completes, the list is joined into a single string using `''.join(result[::-1])`, which reverses the list and then joins its elements into a string. This approach avoids the inefficiencies associated with repeated string concatenation.

3. **Precondition Validation**: Added a check to ensure that the base `b` is within the valid range (2 to 36). If the base is out of this range, a `ValueError` is raised, indicating an invalid input.

By making these changes, the repaired function should behave correctly and efficiently for all valid inputs. It will now handle edge cases appropriately and avoid potential performance issues related to string manipulation.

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

### Bug
The original `knapsack` function has a logical error in its nested loop structure. Specifically, the inner loop iterates over all possible capacities from 1 to `capacity`, which is incorrect for the knapsack problem. In the knapsack problem, we need to iterate over the capacities in reverse order to avoid reusing previously computed values incorrectly.

### Fix
The fix involves changing the inner loop to iterate from `capacity` down to `weight`. This ensures that when updating the `memo` dictionary, we only consider valid capacities that have not been updated yet by previous iterations.

```python
for j in range(capacity, weight - 1, -1):
    memo[j] = max(memo[j], memo[j - weight] + value)
```

### Why it works
By iterating from `capacity` down to `weight`, we ensure that each item's inclusion in the knapsack is considered only once per capacity level. This prevents the overwriting of previously computed optimal solutions, which is crucial for correctly solving the knapsack problem.

### Behavioral impact
After the repair, the program will now correctly compute the maximum value that can be obtained without exceeding the given capacity. The output will match the expected results for the knapsack problem.

For example, running the repaired function with the provided example input:

```python
print(knapsack(100, [(60, 10), (50, 8), (20, 4), (20, 4), (8, 3), (3, 2)]))
```

will produce the correct output:

```
19
```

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

### What Was Wrong?

The original `shortest_paths` function is intended to implement the Bellman-Ford algorithm for finding the shortest paths from a source node to all other nodes in a weighted graph. However, it has several issues:

1. **Incorrect Update Logic**: In the inner loop, the line `weight_by_edge[u, v] = min(weight_by_node[u] + weight, weight_by_node[v])` is incorrect because it updates the weight of the edge itself rather than updating the distance to node `v`.

2. **Unnecessary Edge Weight Update**: The update logic inside the inner loop should only affect the distances to nodes, not the edge weights themselves.

3. **Inefficient Looping**: The outer loop iterates over the number of nodes minus one times, which is correct for the Bellman-Ford algorithm. However, the inner loop incorrectly uses `(u, v)` instead of just `v` when updating the distance to node `v`.

### What Changed?

To fix these issues, the changes made were:

1. **Corrected Distance Update**: Updated the line `weight_by_node[v] = min(weight_by_node[v], weight_by_node[u] + weight)` to correctly update the distance to node `v`.

2. **Removed Unnecessary Edge Weight Update**: Removed the line `weight_by_edge[u, v] = min(weight_by_node[u] + weight, weight_by_node[v])` since it was unnecessary and incorrect.

### Why the Repaired Version Should Work?

The repaired version now correctly implements the Bellman-Ford algorithm. It initializes the distance to the source node as 0 and sets all other distances to infinity. Then, it relaxes all edges up to `n-1` times (where `n` is the number of nodes). During each relaxation step, it checks if the current known distance to a node can be improved by going through another node. If so, it updates the distance.

This process ensures that after `n-1` iterations, the shortest paths from the source node to all other nodes have been found, assuming there are no negative-weight cycles in the graph. This aligns with the theoretical guarantees of the Bellman-Ford algorithm.

---
