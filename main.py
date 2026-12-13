#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver for grid mazes.

Reads the batch from $MAKEFUN_INPUT_DIR/<id>.in (default /input) and
writes one answer per maze to $MAKEFUN_OUTPUT_DIR/<id>.out: the
minimum 4-directional steps from S to E, or -1 if unreachable.

Speed notes: each maze is padded with a wall border so neighbour
checks need no bounds tests, visited cells are marked in place in
the bytearray grid, and the breadth-first search runs level by level
with plain lists. Parsing is a single bytes split.
"""

import os


def solve_maze(rows, cols):
    """Breadth-first search over a wall-padded flat grid."""
    width = cols + 2
    wall = b"#" * width
    grid = bytearray(wall)
    for row in rows:
        grid += b"#"
        grid += row
        grid += b"#"
    grid += wall
    start = grid.index(83)  # 'S'
    grid[start] = 35  # '#': visited, so no separate visited set
    queue = [start]
    distance = 0
    while queue:
        distance += 1
        next_queue = []
        append = next_queue.append
        for pos in queue:
            for nb in (pos - 1, pos + 1, pos - width, pos + width):
                cell = grid[nb]
                if cell == 69:  # 'E'
                    return distance
                if cell != 35:
                    grid[nb] = 35
                    append(nb)
        queue = next_queue
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        tokens = handle.read().split()
    count = int(tokens[0])
    index = 1
    answers = []
    for _ in range(count):
        rows = int(tokens[index])
        cols = int(tokens[index + 1])
        index += 2
        maze = tokens[index:index + rows]
        index += rows
        answers.append(str(solve_maze(maze, cols)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
