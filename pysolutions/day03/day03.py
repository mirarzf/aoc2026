import numpy as np 

def checkCorners(grid, corners): 
    for corner in corners: 
        if grid[corner] == 0: 
            return False 
    return True 

def getTreesAt(grid, pos): 
    i, j = pos 
    nbOfTrees = 0 
    for c in range(min(grid.shape[0]-pos[0], grid.shape[1]-pos[1])): 
        corners = [pos, (i+c, j), (i+c, j+c), (i, j+c)]
        if checkCorners(grid, corners): 
            nbOfTrees += 1 
    return nbOfTrees

def solve(inputfile, puzzlepart): 
    f = open(inputfile, 'r')
    lines = f.readlines()
    f.close()

    retval = 0

    grid = np.zeros((len(lines), len(lines[0])))

    for i in range(grid.shape[0]): 
        for j in range(grid.shape[1]): 
            if grid[i,j] == 1: 
                retval += getTreesAt(grid, (i,j))

    return retval 
# Part 1: 
# Part 2: 
