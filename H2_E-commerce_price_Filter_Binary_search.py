def binary_search(price,traget):
    start = 0
    end = len(price) -1
    while start <= end:
        middle = (start + end) // 2
        if price[middle] == traget:
            return middle
        elif traget > price[middle]:
            start = middle + 1
        else:
            end = middle - 1
    return -1