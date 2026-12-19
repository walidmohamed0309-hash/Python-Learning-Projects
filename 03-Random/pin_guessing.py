
import random
pin_code= random.randint(1000,9999)

user_input= int(input("enter a 4 degit pin code "))

if len(str(user_input)) != 4 :
    print("pleas enter 4 degits")
elif user_input == pin_code :
    print("success! pin code matched")
else:
    print("failure! pin code did not match")
    print(f"the computer generated this pin : {pin_code}")