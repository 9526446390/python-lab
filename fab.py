a=0
b=1
limit=int(input("enter the limit:"))
print(a)
print(b)
for i in range(limit-2):
    c=a+b
    a=b
    b=c
    print(c)