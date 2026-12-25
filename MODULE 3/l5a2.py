import random

while True:

    user_action = input("Enter rock, paper, or scissors: ").lower()

    possible_actions = ["rock", "paper", "scissors"]

    computer_action = random.choice(possible_actions)

    print(f"\nYou chose: {user_action}")
    print(f"Computer chose: {computer_action}")

    if user_action == computer_action:
        print("It's a tie!")

    elif user_action == "rock":
        if computer_action == "scissors":
            print("You win! Rock breaks scissors.")
        else:
            print("You lose! Paper covers rock.")

    elif user_action == "paper":
        if computer_action == "rock":
            print("You win! Paper covers rock.")
        else:
            print("You lose! Scissors cut paper.")

    elif user_action == "scissors":
        if computer_action == "paper":
            print("You win! Scissors cut paper.")
        else:
            print("You lose! Rock breaks scissors.")

    else:
        print("Invalid choice! Please enter rock, paper, or scissors.")

    play_again = input("\nDo you want to play again? (y/n): ").lower()

    if play_again != "y":
        print("Thanks for playing! Goodbye!")
        break