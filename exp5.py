a = int(input("Enter first Number: "))
b = int(input("Enter secound Number: "))
c = int(input("Enter Third Number: "))

if a >b & a>c:
    print("Largest Number: ",a)
elif b>c:
    print("Largest Number:" ,b)
else:
    print("Largest Number: ",c)