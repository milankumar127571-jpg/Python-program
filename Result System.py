
m1 = float(input("Enter marks of Subject 1: "))
m2 = float(input("Enter marks of Subject 2: "))
m3 = float(input("Enter marks of Subject 3: "))
m4 = float(input("Enter marks of Subject 4: "))

total = m1 + m2 + m3 + m4
percentage = total / 4

print("Total Marks:", total)
print("Percentage:", percentage)


if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40:
    print("Result: FAIL")
    print("Grade: With Held")

else:
    print("Result: PASS")
    
    if percentage >= 75:
        print("Grade: Distinction")
    elif percentage >= 60:
        print("Grade: First Class")
    elif percentage >= 50:
        print("Grade: Second Class")
    elif percentage >= 40:
        print("Grade: Pass Class")
