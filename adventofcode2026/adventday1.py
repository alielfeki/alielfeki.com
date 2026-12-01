file = open("adventtxt1.txt", "r")
lines = file.readlines()
biggestCounter : int = 0
alreadyDone : list[str] = ["placeholder"]
theActualCoords : list[tuple[int,str]] = [(0,"0")]
n : int = 0
for i in range(n,len(lines)):
    biggestCounter = 0
    currentString : str = lines[i]
    currentString = currentString.replace("\n","")
    if currentString not in alreadyDone:
        for w in range(n+1,len(lines)):
            compString : str = lines[w]
            compString = compString.replace("\n","")
            if currentString == compString:
                biggestCounter += 1
        alreadyDone.append(currentString)
        theActualCoords.append((biggestCounter, currentString))
        biggestCounter = 0
    n += 1
theActualCoords = sorted(theActualCoords, key = lambda x: x[0])
mostCommon : list[tuple[int,str]] = theActualCoords[-3:]
leastCommon : list[tuple[int,str]] = theActualCoords[1:4] #Since we have to disregard the placeholder
partOneValues : list[int] = [int(x[1]) for x in mostCommon]
partTwoValues : list[int] = [int(x[1]) for x in leastCommon]
partOneSol : int = 1 
partTwoSol : int = 1
for num in partOneValues:
    partOneSol = partOneSol * num
for num in partTwoValues:
    partTwoSol = partTwoSol * num
print(partOneSol) # Part One Solution
print(partTwoSol) # Part Two Solution
