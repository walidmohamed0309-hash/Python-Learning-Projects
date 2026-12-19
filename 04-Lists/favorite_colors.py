colors=[]
fav_color = input("Add the first color you like:")
colors.append(fav_color)
choice =input("Do you want to add more colors? Yes or No?").lower()
if choice == "yes" :
    fav_color =input("Add another color to the list:")
    colors.append(fav_color)
    print("The colors you like are:")
    print(colors)
else:
    print("The color you like is:")
    print(colors)