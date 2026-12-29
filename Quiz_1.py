print("--------QUIZ----- ")
c=0

print(" 1 Addition is 2+3")
print("1 (5)   2(0)  3(8)  4(9)")
p1=int(input("Enter your choice "))
if(p1==1):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print(" 2 Subtraction of 3-2")
print("1 (5)    2(0)  3(8)  4(1)")
p1=int(input("Enter your choice "))
if(p1==4):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print(" 3 Multiplying 1*9")
print("1 (5)    2(9)  3(8)  4(0)")
p1=int(input("Enter your choice "))
if(p1==2):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print(" 4 dividing 9/0")
print("1 (5)    2(9)  3(8)  4(0)")

p1=int(input("Enter your choice "))
if(p1==4):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print("5 Addition of 2+2+3")
print("1 (5)    2(9)  3(8)  4(7)")
p1=int(input("Enter your choice "))
if(p1==1):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print("total Score is ",c,"/5")






