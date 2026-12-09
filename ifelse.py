#nested loops
# score=85
# if score >=0:
#     if score <=100:
#         if score>=40:
#             print ("You passed")
#         else:
#             print("You failed")
#     else:
#         print("error! score fannot be over 100")
# else:
#     print("error! score cannot be negative")

#GUARD CLAUSES
score=85
if score<0:
    print("error! score cannot be negative")
elif score>100:
    print("error! score cannot be over 100")
elif score>=40:
    print("You passed")
else:
    print("You failed")
