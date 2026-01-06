Student Grade Program

name = input("Enter student's name: ")
score = float(input("Enter test score: "))

if score >= 90:
grade = "A"
elif score >= 80:
grade = "B"
elif score >= 70:
grade = "C"
elif score >= 60:
grade = "D"
else:
grade = "F"

if score >= 60:
result = "passes"
else:
result = "fails"

print(name, "passes with grade", grade if score >= 60 else name + " fails with grade " + grade)






Leap your program

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
print(year, "is a leap year")
else:
print(year, "is not a leap year")






Salary Tax Calculator

salary = float(input("Enter your salary: "))

if salary <= 1000:
tax_rate = 0.20
elif salary <= 2500:
tax_rate = 0.15
else:
tax_rate = 0.10

tax_value = salary * tax_rate
remaining_salary = salary - tax_value

print(
"Your salary is", salary,
"of which", tax_value, "is tax",
"and you take home", remaining_salary
)




Largest Number Program

num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))
num3 = float(input("Enter number 3: "))

largest = max(num1, num2, num3)

print(
"Between", num1, ",", num2, "and", num3, ",",
largest, "is the largest number"
)
