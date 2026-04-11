from grid import Grid
from astar import astar
from visualization import run_visualization

def main():
    grid = Grid(20, 20)
    start = (0, 0)
    end = (19, 19)

    path = astar(grid.grid, start, end)
    run_visualization(grid, path)
  
if __name__ == "__main__":
    main()
