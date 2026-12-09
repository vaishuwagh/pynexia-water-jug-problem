"""
Water Jug Problem using Breadth-First Search (BFS)
Example: 4-litre jug and 3-litre jug; measure exactly 2 litres.
"""

from collections import deque

JUG_A_CAPACITY = 4
JUG_B_CAPACITY = 3
TARGET = 2


def get_next_states(state):
    """Return all valid states reachable in one operation."""
    a, b = state
    next_states = []

    # Fill either jug
    next_states.append(((JUG_A_CAPACITY, b), "Fill Jug A"))
    next_states.append(((a, JUG_B_CAPACITY), "Fill Jug B"))

    # Empty either jug
    next_states.append(((0, b), "Empty Jug A"))
    next_states.append(((a, 0), "Empty Jug B"))

    # Pour Jug A into Jug B
    amount = min(a, JUG_B_CAPACITY - b)
    next_states.append(((a - amount, b + amount), "Pour Jug A into Jug B"))

    # Pour Jug B into Jug A
    amount = min(b, JUG_A_CAPACITY - a)
    next_states.append(((a + amount, b - amount), "Pour Jug B into Jug A"))

    # Remove unchanged states and duplicates
    unique = []
    seen = set()
    for next_state, action in next_states:
        if next_state != state and next_state not in seen:
            unique.append((next_state, action))
            seen.add(next_state)
    return unique


def solve_water_jug():
    """Use BFS to find the shortest sequence that reaches the target."""
    start = (0, 0)
    queue = deque([start])
    parent = {start: None}
    action_used = {}

    while queue:
        current = queue.popleft()
        a, b = current

        if a == TARGET or b == TARGET:
            path = []
            state = current
            while state is not None:
                path.append((state, action_used.get(state, "Start")))
                state = parent[state]
            path.reverse()
            return path

        for next_state, action in get_next_states(current):
            if next_state not in parent:
                parent[next_state] = current
                action_used[next_state] = action
                queue.append(next_state)

    return None


def main():
    print("WATER JUG PROBLEM USING BREADTH-FIRST SEARCH")
    print(f"Jug A capacity: {JUG_A_CAPACITY} litres")
    print(f"Jug B capacity: {JUG_B_CAPACITY} litres")
    print(f"Target: exactly {TARGET} litres in either jug")
    print()

    solution = solve_water_jug()

    if solution is None:
        print("No solution exists for the given capacities and target.")
        return

    print("Solution (shortest path found by BFS):")
    print("Step | Operation                  | Jug A | Jug B")
    print("-" * 55)

    for step, (state, action) in enumerate(solution):
        a, b = state
        print(f"{step:>4} | {action:<26} | {a:>5} | {b:>5}")

    print("\nTarget reached successfully!")


if __name__ == "__main__":
    main()
