student = ["Amit","Riya","Rahul","Neha","Nilesh"]

search = "Riya"

found = False

for i in range(len(student)):
    if student[i] == search:
        print("Student founf in index:",i)
        found = True
        break
if found == False:
    print("Student not found")