# Water Jug Problem using BFS

## Pynexia Tech – Artificial Intelligence, Cohort 2 (AI-02-12-2026)

### 1. Problem statement
There are two unmarked water jugs:
- Jug A capacity: 4 litres
- Jug B capacity: 3 litres

Both jugs start empty. The objective is to measure exactly 2 litres in either jug.

### 2. Aim
To represent the Water Jug Problem as a state-space search problem and solve it using Breadth-First Search (BFS).

### 3. State representation
A state is represented as `(a, b)`, where:
- `a` is the current amount of water in Jug A.
- `b` is the current amount of water in Jug B.

Initial state: `(0, 0)`  
Goal condition: `a == 2` or `b == 2`

### 4. Allowed operations
1. Fill Jug A.
2. Fill Jug B.
3. Empty Jug A.
4. Empty Jug B.
5. Pour Jug A into Jug B until Jug A is empty or Jug B is full.
6. Pour Jug B into Jug A until Jug B is empty or Jug A is full.

### 5. Algorithm
1. Put the initial state `(0, 0)` into a FIFO queue.
2. Mark the initial state as visited.
3. Remove the front state from the queue.
4. If either jug contains 2 litres, the goal is reached.
5. Otherwise, generate all valid states using the six operations.
6. Add each unvisited state to the queue and record its parent and operation.
7. Repeat until the goal is found or the queue becomes empty.
8. Reconstruct and display the path from the initial state to the goal.

### 6. Why BFS?
BFS explores states level by level. Since every operation has equal cost, BFS finds a solution with the minimum number of operations.

### 7. How to run
Python 3 is required. No external packages are needed.

```bash
python water_jug.py
```

### 8. Expected result
The program prints the sequence of states and operations from `(0, 0)` until exactly 2 litres are measured.

### 9. Conclusion
The Water Jug Problem can be represented using states and operators. BFS systematically explores the state space and finds a shortest sequence of operations that reaches the target quantity.
