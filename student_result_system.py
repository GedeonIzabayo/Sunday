
# AI helped a little.

name = input("Enter a student name: ")
sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))

total = sub1 + sub2 + sub3
average = total / 3

if average >= 80 and average <= 100:
    grade = "A"

elif average >= 70 and average <= 79:
    grade = "B"

elif average >= 600 and average <= 69:
    grade = "C"

elif average >= 50 and average <= 59:
    grade = "D"
else:
    grade = "F"


if average >= 50:
    result = "PASS"
else:
    result = "FAIL"

if sub1 >= 70 and sub2 >= 70 and sub3 >= 70:
    distinction = "YES"
else:
    distinction = "NO"


print("Total:", total)
print("Average:", average)
print("Grade:", grade)
print("Result:", result)
print("Distinction:", distinction)


