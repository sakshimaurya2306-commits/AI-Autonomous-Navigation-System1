import random

class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = self.create_grid()

    def create_grid(self):
        grid = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                if random.random() < 0.2:
                    row.append(1)  # obstacle
                else:
                    row.append(0)
            grid.append(row)
        return grid