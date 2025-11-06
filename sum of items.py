list=[]
sum=0
limit=int(input("enter a limit:"))
print("enter",limit,"number")
for i in range(limit):
    list2=int(input())
    list.append(list2)
print(list)
for i in list:
    sum=sum+i
print("sum of list",sum)