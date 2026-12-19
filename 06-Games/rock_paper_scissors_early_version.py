import random

# save Ascii in varibales
rock_ascii= """

    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

"""

paper_ascii ="""

    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

"""

Scissors_ascii ="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

"""

print("\nWelcome to the Rock ,Paper ,Csissors game :")
confirm= input ("Press Enter to continue or type (Help) for the rules ").lower()

if confirm == "help":
    print("""
                ********Rules*******
          1) you chose and the computer chooses
          2)Rock smashes Sissors -> Rock wins
          3)Scissors cut paper -> Scissors win
          4)Paper covers Rock -> Paper wins
""")
user_choice= input("Enter your choice (rock,paper,scissors):").lower()

if user_choice not in ["rock", "paper","scissors"]:
    print("Invalid choice . Plrase run the program again and chooce rock,paper,scissors.")
else:
    #Display user choice in ascii
    if user_choice == "rock":
        print(f"\n You chose:\n {rock_ascii}")
    elif user_choice == "paper":
        print(f"\n You chose: \n {paper_ascii}")
    else:
        print(f"\n You chose: \n {Scissors_ascii}")

        #computer choice 
        computer_choice =random.choice (["rock","paper","scissors"])

        if computer_choice == "rock":
            print(f"Computer chose : \n {rock_ascii}")
        elif computer_choice == "paper":
            print(f"Computer chose : \n {paper_ascii}")
        else:
            print(f"Computer chose : \n {Scissors_ascii} ")


            #Determine the winner 
            if user_choice == computer_choice:
                print("It's a tie!")
            elif (
                    (user_choice == "rock" and computer_choice == "scissors")
                    or
                    (user_choice == "paper" and computer_choice == "rock")
                    or
                    (user_choice == "scissors" and computer_choice == "paper")
                ):
                print(f"You win! {user_choice} beats {computer_choice}.")
            else:
                print(f"You lose! {computer_choice} beats {user_choice}.")