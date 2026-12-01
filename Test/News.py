
marks = []

for i in range(5):
    mark = float(input(f"Enter subject {i+1} marks: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)

print("Total:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")
