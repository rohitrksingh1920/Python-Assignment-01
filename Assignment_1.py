#area of square and perimeter of square

side = float(input("Enter the length of a side of the square: "))
area = side ** 2
perimeter = 4 * side
print("Area of the square:", area)
print("Perimeter of the square:", perimeter)

#print the pattern
rows = int(input("entre a no.:"))
for i in range(1, rows+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

#fibonacci recursive approach
def fib(n):
    if n==0:
        return 0
    if n==1:
        return 1
    else:
        return fib(n-2)+fib(n-1)
n = int(input("entre a no. :"))
for i in range(n):
    print(fib(i), end=" ")

#fibonacci non-recursive approach
def fib():
    n = int(input("entre a no.:"))
    n1 = 0
    n2 = 1
    print(n1, end=" ")
    print(n2, end=" ")
    for i in range(2, n):
        result = n1 + n2
        n1 = n2
        n2 = result
        print(result, end=" ")
fib()

#calculate avg of the marks and assign grade
phy = float(input("Enter the marks obtained: "))
chem = float(input("Enter the marks obtained: "))
maths = float(input("Enter the marks obtained: "))
eng = float(input("Enter the marks obtained: "))
comp = float(input("Enter the marks obtained: "))
average_marks = (phy + chem + maths + eng + comp) / 5
print("Average marks:", average_marks)

if average_marks >= 90:
    grade = 'A'
elif average_marks >= 80:
    grade = 'B'
elif average_marks >= 70:
    grade = 'C'
elif average_marks >= 60:
    grade = 'D'
else:
    grade = 'F'
print("Grade:", grade)

#accept employee's basic salary and calculate gross salary using following rules
basic_salary = float(input("Enter the basic salary of the employee: "))
hra = 0.20 * basic_salary
da = 0.40 * basic_salary

gross_salary = basic_salary + hra + da
print(f"Basic Salary of the employee: {basic_salary:.2f}")
print(f"Gross Salary of the employee: {gross_salary:.2f}")
print(f"HRA of the employee: {hra:.2f}")
print(f"DA of the employee: {da:.2f}")
