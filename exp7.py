# Program to print Fibonacci series up to N terms

n = int(input("Enter the number of terms: "))

# First two terms
a = 0
b = 1

print("\nFibonacci Series:")

if n <= 0:
    print("Please enter a positive number.")
elif n == 1:
    print(a)
else:
    print(a, b, end=" ")
    
    for i in range(2, n):
        c = a + b
        print(c, end=" ")
        a = b
        b = c