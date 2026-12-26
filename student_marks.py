
name = input("Enter student name: ")
marks1 = int(input("Enter marks of Subject 1: "))
marks2 = int(input("Enter marks of Subject 2: "))
marks3 = int(input("Enter marks of Subject 3: "))

total = marks1 + marks2 + marks3
percentage = (total / 300) * 100

print("Student Name:", name)
print("Total Marks:", total, "/ 300")
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B")
elif percentage >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")
