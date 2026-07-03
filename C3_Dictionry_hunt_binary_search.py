def binary_search(word,search):
    low = 0
    high = len(word) - 1
    while low == word:
        mid = (high + low) // 2
        if word[mid] ==  search:
            return mid
        elif word[mid] < search:
            low = mid + 1
        else:
            high = mid - 1
    return -1
word = ["apple","Ball","Cat","dog","Banana"]

search = "banana"

result = binary_search(word,search)

if result != 1:
    print("Found in index",result)
else:
    print("not found index")
