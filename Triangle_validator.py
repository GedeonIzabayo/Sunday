a = int(input("Enter side length a: "))
b = int(input("Enter side length b: "))
c = int(input("Enter side length c:"))

print("Triangle whose these sides is: ")

if a + b > c and a + c > b and b+ c > a:
    if a == b == c:
        print("This is Equilateral Triangle")

    elif a == b or a == b or b == c:
        print("Isosceles Triangle")

    else:
        print("Scalene Triangle")





