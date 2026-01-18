
#chatgpt used 😎

units = float(input("Enter number of units consumed: "))
bill = 0

if units <= 50:
    bill = 0

elif units <= 100:
    bill = (units - 50) * 20

elif units <= 150:
    bill = (100 * 20) + (units - 150 ) * 30

else:
    bill = (100 * 20) + (100 * 30) + (units - 250) * 50

print("Total bill = ",bill, "frw")