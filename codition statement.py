light=input("colour : ")
if(light=="red"):
    print("stop")
elif(light=="green"):
    print("go")
elif(light=="yellow"):
    print("wait")
else:
    print("invalid colour")

marks=int(input("enter your marks: "))
if(marks>=90):
    print('grade="A"')
elif(marks>=80 and marks<90):
    print('grade="B"')
elif(marks>=70 and marks<80):
    print('grade="c"')
elif(70>marks):
    print('grade="d"')
else:
    print('invalid marks')




