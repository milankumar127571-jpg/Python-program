P = float(input("Enter Principal Amount: "))
R = float(input("Enter Rate of Interest: "))
T = float(input("Enter Time (Years): "))

Amount = P * (1 + R/100) ** T
CI = Amount - P

print("Compound Interest =", CI)
