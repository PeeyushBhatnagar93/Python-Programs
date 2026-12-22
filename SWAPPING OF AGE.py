p=input("Enter your name : ")
q=input("Enter your age : ")
# print("    original data\n    ")
r=input("Enter your name : ")
s=input("Enter your age : ")
print("    original data\n    ")
print(p,"age is",q,"\n")
print(r,"your age is",s)
q,s=s,q
print("after Swapping\n")
print(p,"age is",q)
print(r,"age is",s)

