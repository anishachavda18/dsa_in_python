marks = [85,70,95,60,75]

for i in range(len(marks)):
    min_ind = i
    for j in range(i+1,len(marks)):
        if(marks[j] < marks[min_ind]):
            min_ind = j
    temp = marks[i]
    marks[i] = marks[min_ind]
    marks[min_ind] = temp
print("Sorted marks:",marks)
