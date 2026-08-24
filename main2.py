import random
while True:
    choice = str(input("Pick one of rock, paper, sissors: "))
    actions = ["rock", "paper", "sissors"]
    computer = random.choice(actions)
    print(f"Your choice is {choice} and the computers choice is {computer}")
    if choice == computer:
        print("You have gotten a tie!")
    elif choice == "rock":
        if computer == "paper":
            print("Computer wins!")
        else:
            print("You win!")
    elif choice == "paper":
            if computer == "sisors":
                print("You win!")
            else:
                print("Computer wins!")
    elif choice == "sisors":
            if computer == "rock":
                    print("Comuter wins!")
            else:
                    print("You win!")
    again = input("Do you want to play again:  ")
    if again == "no":
         print("Thanks for playing")
         break


    