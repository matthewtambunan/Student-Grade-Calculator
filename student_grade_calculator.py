
print("Student Grade Calculator")
print("------------------------")

name = input("Enter student name: ")

print("\nEnter student grades:")

math = float(input("Mathematics: "))
informatics = float(input("Informatics: "))
english = float(input("English: "))
physics = float(input("Physics: "))

total = math + informatics + english + physics
average = total / 4

if average >= 90:
    result = "Excellent"
elif average >= 80:
    result = "Very Good"
elif average >= 70:
    result = "Good"
elif average >= 60:
    result = "Fair"
else:
    result = "Needs Improvement"

print("\nStudent Report")
print("------------------------")
print("Name:", name)
print("Total:", total)
print("Average:", round(average, 2))
print("Result:", result)
