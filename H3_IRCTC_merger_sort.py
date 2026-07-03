def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    righ = merge_sort(arr[mid:])

    result  = []

    while len(left) > 0 and len(righ) > 0:
        if left[0] < righ[0]:
            result.append(left.pop(0))
        else:
            result.append(righ.pop(0))
    result.extend(left)
    result.extend(righ)
    return result
        
num = [38,26,43,3,9,83,10]
sorted_num = merge_sort(num)
print("sorted Array",sorted_num)
