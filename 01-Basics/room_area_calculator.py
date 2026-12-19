#برنامج يحسب مساحه

str_length=input("please enter length:\n")
str_width=input("please enter width: \n")
#convert type
length = float(str_length)
width =float(str_width)
#احسب مساحه الغرفه عن طريق ضرب الطول في العرض
erea =length * width
str_erea = str(erea)
print("The total erea is : " + str(erea))
