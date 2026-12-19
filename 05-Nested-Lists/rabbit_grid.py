print("Welcome to place the rabbit")
fild=[["🌿","🌿","🌿"],["🌿","🌿","🌿"],["🌿","🌿","🌿"]]
print(f"{fild[0]} \n{fild[1]} \n{fild[2]}")

 
print("Where should the rabbit go?") 

position= (input("Please choose a row and column"))
row=int(position[0])
column=int(position[1])

fild[row-1][column-1] = "🐰"


print("\n sucsses.....\n")
print(f"{fild[0]} \n{fild[1]} \n{fild[2]}")

