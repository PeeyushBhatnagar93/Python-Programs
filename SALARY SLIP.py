print("          SALARY SLIP\n            ")
print("EMPLOYEE PAYROLL STATEMENT\n")
print("Particulars                            Amount")
a=int(input("enter your Basic Salary: \n"))

b=int(input("enter your HRA:           \n"))
c=int(input("enter your DA:             \n"))
d=int(input("enter your TA:             \n"))
sum=a+b+c
e=int(input("PF Deduction:              \n"))
f=int(input("Tax deduction:             \n"))
# g=int(input("total deduction:           \n"))
s=e+f
t=sum-s
print("Basic Salary:             ",a,"\n")
print("HRA:                      ",b,"\n")
print("DA:                       ",c,"\n")
print("TA:                       ",d,"\n")
print("Gross Salary:             ",sum,"\n")
print("PF:                       ",e,"\n")
print("Tax Deduction:            ",f,"\n")
# print("Total deduction:          ",g,"\n")
print("Net Salary:               ",t,"\n")
