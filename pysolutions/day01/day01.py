def trifusion(liste): 
    if len(liste) < 2: 
        return liste 

    listeA = trifusion(liste[:len(liste)//2])
    listeB = trifusion(liste[len(liste)//2:])
    
    iA, iB = 0, 0
    fusionnee = []
    while iA < len(listeA) and iB < len(listeB): 
        if listeA[iA][1] < listeB[iB][1]: 
            fusionnee.append(listeA[iA])
            iA += 1 
        else: 
            fusionnee.append(listeB[iB])
            iB += 1 
    if iA < len(listeA): 
        fusionnee += listeA[iA:]
    if iB < len(listeB): 
        fusionnee += listeB[iB:]

    return fusionnee 

def solve(inputfile, puzzlepart): 
    f = open(inputfile, 'r')
    lines = f.readlines()
    f.close()

    compteur = 0 
    ids = {}
    for line in lines: 
        id = int(line)
        if id in ids.keys(): 
            ids[id] += 1 
        else: 
            ids[id] = 1 

    ids_counter = [(key, ids[key]) for key in ids.keys()]

    ids_counter_sorted = trifusion(ids_counter)
    
    if puzzlepart == 1: 
        # 147517440 
        return ids_counter_sorted[-1][0]*ids_counter_sorted[-2][0]*ids_counter_sorted[-3][0]
    else: 
        # 333520242 
        return ids_counter_sorted[0][0]*ids_counter_sorted[1][0]*ids_counter_sorted[2][0]
