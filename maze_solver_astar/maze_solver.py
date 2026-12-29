# Maze Solver using A* Search
# 0 = open cell, 1 = wall

import heapq

MAZE = [
    [0, 0, 0, 1, 0, 0],
    [1, 1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0],
]

START = (0, 0)
GOAL = (4, 5)


def heuristic(a, b):
    """Manhattan distance between two grid positions."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(position):
    row, col = position
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < len(MAZE) and 0 <= nc < len(MAZE[0]):
            if MAZE[nr][nc] == 0:
                yield (nr, nc)


def astar(start, goal):
    frontier = [(heuristic(start, goal), 0, start)]
    came_from = {}
    cost_so_far = {start: 0}

    while frontier:
        _, current_cost, current = heapq.heappop(frontier)
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return list(reversed(path))

        if current_cost != cost_so_far[current]:
            continue

        for neighbor in get_neighbors(current):
            new_cost = current_cost + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)
                heapq.heappush(frontier, (priority, new_cost, neighbor))
                came_from[neighbor] = current

    return None


def display(path):
    path_cells = set(path or [])
    for r, row in enumerate(MAZE):
        symbols = []
        for c, cell in enumerate(row):
            pos = (r, c)
            if pos == START:
                symbols.append("S")
            elif pos == GOAL:
                symbols.append("G")
            elif pos in path_cells:
                symbols.append("*")
            elif cell == 1:
                symbols.append("#")
            else:
                symbols.append(".")
        print(" ".join(symbols))


if __name__ == "__main__":
    result = astar(START, GOAL)
    if result:
        print("Path found:", result)
        print("Number of steps:", len(result) - 1)
    else:
        print("No path found.")
    display(result)
