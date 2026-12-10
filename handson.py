list=["milk","bread","eggs","chicken"]
print(list)
list.append("butter") #adds butter in list
list.remove("bread") #remove bread in list
print(list)
length=len(list) #prints the length of the list
print(length)

office_location=("Kathmandu", 44600) #small brackets define tuples
print("office location:", office_location[0])

#student grade tracker
student_scores={"ram":85, "sita":92 ,"gita":78}
student_scores.get("hari") #returns None because key hari does not exist in the dictionary
print(student_scores.get("hari", "No score available")) #returns No score available because key hari does not exist in the dictionary

student_scores["hari"]=88 #adds a new key value pair in the dictionary

print("student_scores:", student_scores)


#duplicate email remover
duplicates=["a@text.com", "b@text.com", "a@text.com", "c@text.com"]

set(duplicates) #converts list to set and removes duplicates
print(set(duplicates))
length=len(set(duplicates)) #prints the length of the set
print(length)







