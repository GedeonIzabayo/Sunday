year = int(input("Enter a year: "))

if year % 400 == 0:
    print("This is a century leap year")

elif year % 400 != 0:
    print("This is not a century leap year")


if year % 4 == 0:
    print("This is a leap year")

else:
    print("This is not a leap year")










