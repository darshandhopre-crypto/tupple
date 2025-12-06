list=[1, 2, 3, 4,4, 5, 6, 7, 8]
list.append(9)#list method does not return any value it only changes its list
list.sort() #arranging list in ascending order
print(list)
list.sort(reverse=True)
print(list)
list.reverse()
print(list)
list.remove(4)
print(list)#removes 4 which comes first time
list.pop(2)
print(list)#removes index 2

print(len(list))
print(list[:len(list)])
print(list[1])
print(list[-5:])
print(list[2:5])
print(list[-5:-1])

fruits=["apple","banana"]
fruits.append("pineapple")
print(fruits)
fruits.sort()
print(fruits)
fruits.sort(reverse=True)
print(fruits)
fruits.reverse()
print(fruits)
fruits.insert(1,"dog")#you can add string or int value in middle of the list just like append but from specific index
print(fruits)








