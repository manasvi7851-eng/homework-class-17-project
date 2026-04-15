import random
choices = ["rock","paper","scissors"]
comp_choice = random.choice(choices)
running = True
while running:
    user_choice = str(input("Enter your choice: "))
    if user_choice == comp_choice: 
        print("It's a tie!")
    elif user_choice == "rock":
        if comp_choice == "scissors":
            print("Rock wins over scissors! You win!")
        else:
            print("Paper wins over rock! You lose.")
    elif user_choice == "paper":
        if comp_choice == "rock":
            print("Paper wins over rock! You win!")
        else:
            print("Scissors wins over paper! You lose.")
    elif user_choice == "scissors":
        if comp_choice == "paper":
            print("Scissors wins over paper! You win!")
        else:
            print("Rock wins over scissors! You lose.")