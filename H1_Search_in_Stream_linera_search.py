def linear_search(spam_ids,target):
    for i in range(len(spam_ids)):
        if spam_ids[i] == target:
            return True
    return False
spam_ids = [101,205,309,450,550]

target = 309

if linear_search(spam_ids,target):
    print("spam ID found")
else:
    print("spam id not found")