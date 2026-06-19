name = input("Enter Student Name: ")
marks = int(input("Enter Marks: "))

if marks >= 80:
    grade = "A"

elif marks >= 50:
    grade = "Pass"

else:
    grade = "Fail"

print("\n----- RESULT -----")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)