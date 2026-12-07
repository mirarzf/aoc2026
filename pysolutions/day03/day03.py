import numpy as np 

def checkCorners(grid, corners): 
    for corner in corners: 
        if grid[corner] == 0: 
            return False 
    return True 

def getTreesAt(grid, pos): 
    i, j = pos 
    nbOfTrees = 0 
    for c in range(1, min(grid.shape[0]-i, grid.shape[1]-j)): 
        corners = [pos, (i+c, j), (i+c, j+c), (i, j+c)]
        if checkCorners(grid, corners): 
            nbOfTrees += 1 
    return nbOfTrees

def getRotatedTreesAt(grid, pos): 
    i, j = pos 
    nbOfTrees = 0 
    for a in range(1, min(grid.shape[0]-i, j+1)): 
        for b in range(1, min(grid.shape[0]-(i+a), grid.shape[1]-j)): 
            corners = [pos, (i+a, j+b), (i+a+b, j+b-a), (i+b, j-a)]
            if checkCorners(grid, corners): 
                nbOfTrees += 1 
    return nbOfTrees

def solve(inputfile, puzzlepart): 
    f = open(inputfile, 'r')
    lines = f.readlines()
    f.close()

    retval = 0

    grid = np.zeros((len(lines), len(lines[0])))
    for i, line in enumerate(lines): 
        for j, e in enumerate(line): 
            if e == '#': 
                grid[i,j] = 1

    for i in range(grid.shape[0]): 
        for j in range(grid.shape[1]): 
            if grid[i,j] == 1: 
                retval += getTreesAt(grid, (i,j))
                if puzzlepart == 2: 
                    retval += getRotatedTreesAt(grid, (i,j))

    return retval 
# Part 1: 355 
# Part 2: 1573 
