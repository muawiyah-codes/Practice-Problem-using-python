# Program to calculate Simple Interest and Compound Interest

# Input values
p = float(input("Enter Principal amount: "))
r = float(input("Enter Rate of interest (in %): "))
t = float(input("Enter Time (in years): "))

# Simple Interest
simple_interest = (p * r * t) / 100

# Compound Interest
amount = p * (1 + r/100) ** t
compound_interest = amount - p

# Display results
print("\nSimple Interest =", simple_interest)
print("Compound Interest =", compound_interest)