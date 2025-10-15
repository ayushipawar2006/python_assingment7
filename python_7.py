amt = int(input())
den = int(input())

notes = {100:0,50:0,20:0,10:0,5:0,2:0,1:0}

match den:
    case 100:
        for d in [100,50,20,10,5,2,1]:
            notes[d] = amt // d
            amt %= d
    case 50:
        for d in [50,20,10,5,2,1]:
            notes[d] = amt // d
            amt %= d
    case 20:
        for d in [20,10,5,2,1]:
            notes[d] = amt // d
            amt %= d
    case 10:
        for d in [10,5,2,1]:
            notes[d] = amt // d
            amt %= d
    case 5:
        for d in [5,2,1]:
            notes[d] = amt // d
            amt %= d
    case 2:
        for d in [2,1]:
            notes[d] = amt // d
            amt %= d
    case 1:
        notes[1] = amt

for d in notes:
    if d <= den:
        print(f"{d} rupees note: {notes[d]}")