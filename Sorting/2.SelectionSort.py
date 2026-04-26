
def SelectionSort(inputData, length ):
    for ind in range(length):
        min = ind
        for comp in range(ind+1,length):
            if(inputData[comp]) < (inputData[min]):
                min = comp
        (inputData[ind]),(inputData[min]) = (inputData[min]),(inputData[ind])


inputData = [2,9,7,8,1,0,-5,4]
length = len(inputData)

SelectionSort(inputData,length)
print(inputData)