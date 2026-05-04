#dictionaryt
student={
    "name":"rahul",
    "age":20,
    "course":"aiml"

}
# print(student)
#
# print(student["name"])
# print(student["age"])
#
#
# #update the data
# student["age"]=30
# print(student)
#
# #add a new key value pair
student["city"]="hyderabad"
print(student)

del student["city"]
print(student)

#key iteration
for key in student:
    print(key)

#value iteration
for value in studemt.values():
    print(value)

#loop through key value pairs
for key,value in student.items():
    print(key,value)