print("==========Electricity Bill==========\n")
a=input("Enter Name of User : \n")
b=input("Enter Address : \n")
c=input("Enter Load : \n")
d=float(input("Enter energy charges : \n"))
e=float(input("Enter Cust. Charges : \n"))
f=float(input("enter ED : \n"))
g=float(input("enter ED Interest : \n"))
h=float(input("enter Adol charges : \n"))
i=float(input("Bill Amount : \n"))
j=float(input("Adj Amount : \n"))

l=d+e+f+g+h+i
m=l-j

print("Electricity Bill : \n")
print("User name : ",a,"\n")
print("Address : ",b,"\n")
print("Load : ",c,"\n")
print("Energy charges : ",d,"\n")
print("Cust. Charges : ",e,"\n")
print("ED : ",f,"\n")
print("ED Interest : ",g,"\n")
print("Adol Charges : ",h,"\n")
print("Bill Amount : ",i,"\n")
print("Adj Amount : ",j,"\n")
print("total amount : ",m,"\n")

# print("       Thank You              ")