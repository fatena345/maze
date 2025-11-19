import numpy as np
import matplotlib.pyplot as plt
import random

#represent a cell
class Cell:
    def __init__(self, r, c):
        self.walls = {
            'North': True,
            'South': True,
            'East': True,
            'West' : True
        }
        self.is_visited = False
        self.row = r
        self.column = c
    def remove_wall(self, direction):
        self.walls[direction]= False
    def has_wall(self,direction):
        return self.walls.get(direction, True)
    
# generating maze by recursive function
# r = order of start cell's row , c = order of start cell's column
# rows = number of rows for all the maze
# cols = number of columns for all the maze
def generate_maze(rows,cols):
    cells = [[Cell(r,c) for c in range(cols)]for r in range(rows)] 
    stack =[]
    stack.append(cells[0][0])
    cells[0][0].is_visited = True
    while  stack:
        top = stack[-1]
        r,c = top.row, top.column
        neighbours = []
        if r>0 :
         n = cells[r-1][c]
         if n.is_visited == False:
          neighbours.append(("North",n))
        if r< rows-1:
         s = cells[r+1][c]
         if s.is_visited == False:
          neighbours.append(("South",s))
        if c<cols-1:
         e = cells[r][c+1]
         if e.is_visited == False:
           neighbours.append(("East",e))
        if c>0:
         w = cells[r][c-1]
         if w.is_visited == False:
           neighbours.append(("West",w))
        if len(neighbours) == 0:
          stack.pop()
        else:
          direction, next_cell = random.choice(neighbours)
          top.remove_wall(direction)
          xDirection =""
          if direction == "North":
           xDirection = "South"
          elif direction  == "South":
           xDirection = "North"
          elif direction == "East":
           xDirection = "West"
          else:
            xDirection = "East"
          next_cell.remove_wall(xDirection)
          next_cell.is_visited = True
          stack.append(next_cell)
    return cells
# convert cells to numpy array 
def convert_pygame(cells):
  rows = len(cells)
  cols = len(cells[0])
  grid = np.ones((rows*2+1,cols*2+1), dtype=np.uint8) 
  for r in range(rows):
    for c in range(cols):
      gr = r*2+1
      gc = c*2+1
      grid[gr,gc] = 0   
      if not cells[r][c].walls['North']:
        grid[gr-1, gc] = 0
      if not cells[r][c].walls['South']:
        grid[gr+1, gc] = 0 
      if not cells[r][c].walls['West']: 
        grid[gr, gc-1] = 0 
      if not cells[r][c].walls['East']: 
        grid[gr, gc+1] = 0
  return grid       



# excution
cells = generate_maze(20,20)
cells[10][0].walls["West"] = 0
cells[19][19].walls['South'] = 0
grid = convert_pygame(cells)

input = [ 0 , 0 , 'South']
output = [19,19,'North']
plt.imshow(grid, cmap ='binary')
plt.show()