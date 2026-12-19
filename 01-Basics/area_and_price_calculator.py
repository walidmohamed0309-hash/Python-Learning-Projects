#برنامج يحسب السعر

length = input("please enter length: \n ")#ادخل الطول
width = input("please enter width: \n ")#ادخل العرض
price = input("how much for 1 meter? \n")#سعر المتر الواحد

float_length = float(length)
float_width = float(width)
float_price = float(price)

area = float_length * float_width#المساحه=الطول *العرض 
total_price = float_price * area#السعر الكلي =المساحه * سعر المتر

str_area = str(area)
str_total_price = str(total_price)

print("The total area is : " + str_area)
print("Give the guy: $" + str_total_price)