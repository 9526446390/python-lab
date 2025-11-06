n=int(input("enter the number"))
print("thr factor of",n,"are")
for i in range(1,n+1):
    if n%i==0:
        print(i)