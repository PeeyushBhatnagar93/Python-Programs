c=int(input(" Enter a number :"))
sum=0
d=0
total=0
for i in range(1,11):
    print(c,"*",i,"=",c*i)
    sum=sum+c
    d=d+i

    total= total+(c*i)
print(  sum,             d,               total)
