sourceList = [1, 2, 3, 4, 5, 6, 7, 8, 11, 34, 53, 66, 32, 68, 90]

finalItemList = []

targetNumber = 75
isTargetFound = False

for firstNumber in range(0, len(sourceList)):
    # print(sourceList[firstNumber])
    for secondNumber in range(firstNumber, len(sourceList)):
        # print(sourceList[secondNumber])
        if targetNumber == sourceList[firstNumber] + sourceList[secondNumber]:
            finalItemList.append((sourceList[firstNumber], sourceList[secondNumber]))
            isTargetFound = True
            break
    if isTargetFound:
        break


print(finalItemList)
