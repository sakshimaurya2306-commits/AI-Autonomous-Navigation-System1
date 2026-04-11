import heapq

def heuristic(a, b):
    # Manhattan distance
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, end):
    rows, cols = len(grid), len(grid[0])

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]

        # 4-direction movement
        neighbors = [(0,1), (1,0), (0,-1), (-1,0)]

        for dx, dy in neighbors:
            neighbor = (current[0] + dx, current[1] + dy)

            x, y = neighbor

            # ✅ Boundary check
            if not (0 <= x < cols and 0 <= y < rows):
                continue

            # ✅ Obstacle check
            if grid[y][x] == 1:
                continue

            temp_g = g_score[current] + 1

            if neighbor not in g_score or temp_g < g_score[neighbor]:
                g_score[neighbor] = temp_g
                f = temp_g + heuristic(neighbor, end)
                heapq.heappush(open_set, (f, neighbor))
                came_from[neighbor] = current

    return []