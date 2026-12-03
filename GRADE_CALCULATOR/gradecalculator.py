
def calculate_grade(average):
    if average >= 90:
        return "A Grade"
    elif average >= 80:
        return "B Grade"
    elif average >= 70:
        return "C Grade"
    elif average >= 60:
        return "D Grade"
    else:
        return "Fail"

marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    mark = float(input("Enter mark: "))

    if mark < 0 or mark > 100:
        print("Invalid mark")
        exit()

    marks.append(mark)

average = sum(marks) / n

print("Total Marks:", sum(marks))
print("Average:", average)
print("Grade:", calculate_grade(average))
