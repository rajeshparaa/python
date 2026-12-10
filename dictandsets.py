#dictionary
# student={
#     "name":"Rajesh", "grade":"A", "course":"Python" #keys and values are separated by colon and each key value pair is separated by comma
# }
# print(student)
# print(student["name"]) #accessing the value of key name
# print(student["grade"]) #accessing the value of key grade
# print(student["course"]) #accessing the value of key course
# #print(student["email"]) #accessing the value of key email which does not exist in the dictionary

# student["age"]=29 #adds a new key value pair in the dictionary
# student["course"] ="AI Engineering" #updates the value of key course
# print(student)

# student.update({"email":"rajesh@example.com"}) #adds a new key value pair in the dictionary
# print(student)

sets={"apple", "banana", "mango", "grapes"}
print(sets)

sets.add("orange") #adds orange in set
sets.remove("banana") #remove banana in set
print(sets)

if "mango" in sets:
    print("mango is available") #checks if mango is available in the set
    print(sets)
    
