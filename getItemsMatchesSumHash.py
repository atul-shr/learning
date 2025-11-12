sourceList = [1, 2, 3, 4, 5, 6, 7, 8, 11, 34, 53, 66, 32, 68, 90]

finalItemList = set()

targetNumber = 75
isTargetFound = False

for item in sourceList:
    if targetNumber - item in finalItemList:
        print(f"Matching numbers are {item} and {targetNumber - item}")
    else:
        finalItemList.add(item)

print(finalItemList)
