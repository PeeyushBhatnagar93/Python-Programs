print("--------QUIZ----- ")
c=0

print(" 1 I....... going to Agra.")
print("1 (is)   2(are)  3(am)  4(on)")
p1=int(input("Enter your choice "))
if(p1==3):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print(" 2 He....... going to market.")
print("1 (was)    2(were)  3(have)  4(of)")
p1=int(input("Enter your choice "))
if(p1==1):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print(" 3 We ...... playing chess.")
print("1 (is)    2(am)  3(are)  4(has)")
p1=int(input("Enter your choice "))
if(p1==3):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print(" She dances ..........")
print("1 (actively)    2(gracefully)  3(lazily)  4(sleep)")

p1=int(input("Enter your choice "))
if(p1==2):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print("5 Mrs Sharma ..... correcting the answer sheet.")
print("1 (is)    2(was)  3(were)  4(has)")
p1=int(input("Enter your choice "))
if(p1==1):
    print("Right Ans")
    c+=1
else:
    print("...WRONG ")

print("total Score is ",c,"/5")







