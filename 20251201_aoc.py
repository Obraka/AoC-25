import os

count = 0

def mover(order, mpos):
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
    if (mpos > 99):
        mpos = mpos - 100
    if (mpos < 0):
        mpos = mpos + 100
    if (mpos == 0):
        count += 1

    return mpos

def main():
    file = os.path.dirname(os.path.realpath(__file__))
    file += "\input1.txt"

    with open(file) as inputfile:
        raw = [line.rstrip() for line in inputfile]  
    pos = 50
    for line in raw:
        pos = mover(line, pos)
    print(f"The solution is {count}")
main()
