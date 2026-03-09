"""
I confirm that this assignment is my own work.

Name: Anes Benmelouka
Module: Artificial Intelligence (IY496)

Program explanation

This program solves a maze using the Breadth-First Search (BFS) algorithm.
The maze is read from a text file and stored as a two-dimensional list.
In the maze, the value 0 represents an open path and the value 1 represents
a wall that cannot be crossed.

The starting position is the top-left cell of the maze and the goal is to
reach the bottom-right cell. BFS is used because it explores the maze step
by step from the starting point. It first checks cells that are closest to
the start before moving further away. Because of this behaviour, when the
finish cell is reached the path found is guaranteed to be the shortest one.

The program uses a queue to keep track of the cells that still need to be
explored. Each element in the queue stores the position in the maze and
the distance from the starting point. The program also keeps a list of
visited cells so that the same position is not checked multiple times.

From each position the program tries to move in four directions:
up, down, left and right. Before moving to a new position the program
checks if the move is valid using the is_safe function. This ensures the
program does not move outside the maze, does not move into a wall and
does not revisit a cell that was already explored.

When the finish position is reached the program prints the shortest
distance from the start to the finish. If the algorithm finishes and
no path exists, the program prints that no path was found.
"""



from collections import deque


def Read_maze(filename):
    """
    Reads the maze from a text file and stores it as a 2D list.
    """
    maze = []
    with open(filename) as file:
        for line in file:
            row = list(map(int, line.split()))
            maze.append(row)
    return maze


def is_Allowed(maze, visited, row, col):
    """
       Checks if moving to a specific position in the maze is allowed.
       """
    rows = len(maze)
    cols = len(maze[0])

    if row < 0 or row >= rows:
        return False

    if col < 0 or col >= cols:
        return False

    if maze[row][col] == 1:
        return False

    if visited[row][col]:
        return False

    return True


def bfs(maze):
    """
        Uses Breadth-First Search to find the shortest path in the maze.
        """
    rows = len(maze)
    cols = len(maze[0])

    start = (0, 0)
    finish = (rows - 1, cols - 1)

    if maze[start[0]][start[1]] == 1 or maze[finish[0]][finish[1]] == 1:
        return -1

    visited = []
    for i in range(rows):
        visited_row = []
        for j in range(cols):
            visited_row.append(False)
        visited.append(visited_row)

    queue = deque()
    queue.append((start[0], start[1], 0))

    visited[start[0]][start[1]] = True

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:

        row, col, distance = queue.popleft()

        if (row, col) == finish:
            return distance

        for dr, dc in directions:

            new_row = row + dr
            new_col = col + dc

            if is_Allowed(maze, visited, new_row, new_col):
                visited[new_row][new_col] = True
                queue.append((new_row, new_col, distance + 1))

    return -1


def print_result(distance):
    """
        Prints the result of the maze search.
        """
    if distance == -1:
        print("No path found")
    else:
        print("Shortest distance:", distance)


def main():

    maze = Read_maze("maze.txt")
    distance = bfs(maze)
    print_result(distance)


main()