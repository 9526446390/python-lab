str=input("enter a string:")
if str.endswith("ing"):
    str= str + "ly"
else:
    str=str+"ing"
print("modiefed string is",str)
