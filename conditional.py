# age=16
# if age >= 18: 
#     print("eligible")
# else:
#     print("not eligible")
    

# age=25
# if age <= 12:
#     print("child")
# elif age <= 19:
#     print("teen")
# elif age <=35:
#     print("adult")
# else:
#     print("elder")

# age=70
# member= False
# if age>=60:
#     if member:
#         print("30% discount")
#     else:
#         print("20% discount")
# else:
#     print("no discount")

def check(x):
    match x:
        case 20 if x%2==0:
            print("its 10")
        case 30:
            print("its 30")
        case _:
            print("invalid")
check(15)

