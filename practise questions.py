#a=int(input("enter a number: "))
#b=int(input("enter a number: "))
#print(not(a>=b))

#wap to print name from user and its len
#str=input("Enter your name: ")
#print(len(str))

#wap to check if a number entered by user is odd or even
#num=int(input("enter number: "))
#if(num%2==0):
 #   print("number is even")
#else:
 #   print("number is odd")

#wap to find the greatest of 3 numbers entered by the user
#a=int(input("enter number a:"))
#b=int(input("enter number b:"))
#c=int(input("enter number c:"))
#if(a>b and a>c):
#    print("a is greater",a)
#elif(b>a and b>c):
#    print("b is greater",b)
#else:
#    print("c is greater",c)

#wap to check if a number is a multiple of 7 or not
#a=int(input("a: "))
#if (a%7==0):
#    print("a is divisible by 7")
#else:
#    print("not divisible")

#wap to find the greatest of 4 numbers entered by the user
#a=int(input("enter a: "))
#b=int(input("enter b: "))
#c=int(input("enter c: "))
#d=int(input("enter d: "))
#if(a>b and a>c and a>d):
#    print("a is greater",a)
#elif(b>a and b>c and b>d):
#    print("b is greater",b)
#elif(c>a and c>b and c>d):
#    print("c is greatest",c)
#elif(d>a and d>c and d>b):
#    print("d is greatest",d)
#elif(a==b or a==c or a==d or b==c or b==d or c==d ):
#    if (a==b and a>c and a>d):
#        print("a&b are greatest ")
#    elif(a==c and a>b and a>d):
#        print("a&c are greatest")
#    elif(a==d and a>b and a>c):
#        print("a&d are greatest")
#    elif(b==c and b>a and b>d):
#        print("b&c are greatest")
#    elif(b==d and b>a and b>c):
#        print("b&d are greates")
#    elif(c==d and c>a and c>b ):
#        print("c&d are greatest")
#    else:
#        print("all are equal mkb aag")

#age =int(input("enter your age: "))
#if (age<18 or age>=75):
#        print("not eligible")
#else:
#    sal=int(input("enter your salary: "))
#    if(age>=18 and sal>=50000):
#        print("you are eligible")
#    elif(age>=35 and age<50 and sal>=100000):
#        print("you cannot take loan of 1000000 ")
#    elif(age>=50 and age<75 and sal>=200000):
#        print("you cannot take loan of 2000000")
#    else:
##        print("not eligible")
#
#a=int(input("a: "))
#b=int(input("b: "))
#c=int(input("c: "))
#
#def verify(*,a,b,c):
#    if a%2==0 and b%2!=0 and c%2!=0:
#        return a+b+c
#    elif a%2!=0 and b%2==0 and c%2==0:
#        return a*b*c
#    else:
#        return "invalid"
#print (verify(a=a,b=b,c=c))

#Q) WAP to ask the user to enter names of their 3 favorite movies and store them in a list
#a=input()
#b=input()
#c=input()
#list=[a,b,c]
#print(list)
#
##second approch
#movie=[]
#movie.append(input("enter 1st movie: "))
#movie.append(input("enter 2st movie: "))
#movie.append(input("enter 3st movie: "))
#print(movie)

#Q) WAP to check  if a list contains a palindrome of elements

#list=[1,2,3,2,1,]
#copy_list= list.copy()
#copy_list.reverse()
#
#if list==copy_list:
#    print("yes")
#else:
#    print("not")
#Q) WAP to count the numbers of students with grade Ain tuple
#tup=("C", "D", "A", "A", "B", "B", "A",)
#print(tup.count("A"))

#Q) store the above vlue in a list & sort them from "A" to "D"
#Q)store following word meanings in a python dictionary
#
#set1={
#    ("float",9.0),("int",9)
#}
#print(set1)
#

#n=int(input())
#sum=0
#for i in range(1,n):
#    sum+=i
#print(sum)
#
n=int(input())

