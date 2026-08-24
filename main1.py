import random
sercret_number = random.randint(0,11)
chances = 0
while True:
    guess1 = int(input("Enter a number: "))
    if guess1 != sercret_number:
        print("You got it wrong ")
        chances = chances + 1
    else:
        print("You won!")
        break
    if chances == 5:
        break
if chances == 5 and sercret_number != guess1:
    print(f"The computer choice {sercret_number}")
