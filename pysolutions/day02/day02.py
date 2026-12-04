def solve(inputfile, puzzlepart): 
    f = open(inputfile, 'r')
    lines = f.readlines()
    f.close()

    program = lines[0]
    retval = 0 

    waypoints = {
        'r': 6, 
        'o': 1, 
        'y': 2, 
        'g': 3, 
        'b': 4, 
        'v': 5
    }

    if puzzlepart == 1: 
        currwp = waypoints['r']
        for nextwp in program: 
            v_nextwp = waypoints[nextwp]
            if v_nextwp == currwp: 
                retval += 6 
            else: 
                retval += (v_nextwp-currwp)%6 
            currwp = v_nextwp

    else: # puzzlepart == 2: 
        compteurs = [0] * 7 
        compteurs[6] = 1 
        for e in program: 
            compteurs[waypoints[e]] += 1 

        # Add all the distances waypoint to same waypoint 
        for c in compteurs: 
            if c > 0: 
                retval += 6*(c-1)

        # Add all the distances between two waypoints check the 0 in counters 
        none_zeros = [6]
        for i in range(6,-1,-1): 
            if compteurs[i] != 0: 
                none_zeros.append(i)
        currwp = waypoints['r']
        for z in none_zeros: 
            v_nextwp = z
            retval += (v_nextwp-currwp)%6 
            currwp = v_nextwp

    if puzzlepart == 1: 
        return retval # 3228 
    else: 
        return retval # 5443
