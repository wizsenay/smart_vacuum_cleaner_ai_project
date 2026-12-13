
from collections import deque


def bfs(start, goal, rows, cols, obstacles):

    # Queue stores positions to explore
    queue = deque([start])

    # Track visited positions
    visited = {start}

    # Remember where each position came from
    parent = {start: None}

    # Possible movements: up, down, left, right
    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:

        current = queue.popleft()

        # Check whether we reached the goal
        if current == goal:
            break

        row, col = current

        # Explore neighboring cells
        for row_change, col_change in directions:

            new_row = row + row_change
            new_col = col + col_change

            neighbor = (new_row, new_col)

            # Check grid boundaries
            if not (0 <= new_row < rows and
                    0 <= new_col < cols):
                continue

            # Ignore obstacles and visited cells
            if neighbor in obstacles or neighbor in visited:
                continue

            visited.add(neighbor)
            parent[neighbor] = current

            queue.append(neighbor)

    # No path found
    if goal not in parent:
        return []

    # Reconstruct the path
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return path



if __name__ == "__main__":

    test_path = bfs(
        (1, 1),
        (10, 15),
        15,
        20,
        [
            (2, 3),
            (2, 4),
            (3, 4),
            (5, 7),
            (6, 7),
            (7, 7),
            (9, 10),
            (9, 11)
        ]
    )

    print("Calculated path:")
    print(test_path)

    print("Number of positions:", len(test_path))
