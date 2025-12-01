import os

count = 0
clicks = 0

def zeroer(order, mpos, mode):
    global count
    turn = ""
    direction = order[0]
    for i in range(1,len(order)):
        turn += order[i]
    turn = int(turn)
    match direction:
        case "L":
            mpos = mpos - turn
        case "R":
            mpos = mpos + turn
    while (mpos > 99):
        mpos = mpos - 100
        if (mode == 1):
            count += 1
            if (mpos == 0):
                return mpos
    while (mpos < 0):
        mpos = mpos + 100
        if (mode == 1):
            count += 1
            if (mpos == 0):
                return mpos
    if (mpos == 0):
        count += 1

    return mpos

def clicker(order, mpos):
    global clicks
    turn = ""
    direction = order[0]
    for i in range(1,len(order)):
        turn += order[i]
    turn = int(turn)

    match direction:
        case "L":
            mpos = mpos - turn
        case "R":
            mpos = mpos + turn
    
    while (1):
        # Check if valid location (except 0) and return new position but no clicks
        if (mpos <= 99 and mpos > 0):
            return mpos
        # Exactly landing on 0 gives a click and returns the position
        if (mpos == 0):
            return mpos
        # Too high, remove 100 and add a click, break if exact 0 again
        while (mpos > 99):
            mpos = mpos - 100
            clicks += 1
            
            if (mpos == 0):
                return mpos     
        
        while (mpos < 0):
            mpos = mpos + 100
            clicks += 1

            if (mpos == 0):
                return mpos
   


def main():
    global count
    file = os.path.dirname(os.path.realpath(__file__))
    file += "\input1.txt"

    with open(file) as inputfile:
        raw = [line.rstrip() for line in inputfile]  
    pos = 50
    for line in raw:
        pos = zeroer(line, pos, 0)
    print(f"The first solution is {count}")

    # Part Two
     
    pos = 50
    for line in raw:
        pos = clicker(line, pos)
        
    print(f"The second solution is {clicks}")


main()
