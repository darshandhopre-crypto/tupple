#we can create and store values in form of list,tuple,dictionary inside a dictionary
student={
    "name":"darshan",
    "subjects":["phy","che","math"],
    "marks":{
        "phy":35,
        "che":22,
        "math":20,
    },
}
print(student)
print(student["marks"]["che"])
print(list(student.keys()))
print(student.keys())
print(student.values())
print(list[student.items()])
print(student.items())
#pair=list(student.items())
#print(pair[0])
print(student.get("marks"))
student.update({"city":"delhi"})
print(student)

