import random


def play_cricket():
    def get_random_number():
        return random.randint(1, 6)

    def play_inning(is_user_batting):
        runs, wickets, balls = 0, 0, 12
        while balls > 0 and wickets < 2:
            user_choice = int(input("Choose a number between 1 and 6: "))
            computer_choice = get_random_number()
            print(f"Computer chose: {computer_choice}")
            if user_choice == computer_choice:
                print("Wicket!")
                wickets += 1
            else:
                runs += user_choice if is_user_batting else computer_choice
            balls -= 1
            print(f"Runs: {runs}, Wickets: {wickets}, Balls left: {balls}")
        return runs

    choice = input("Do you want to bat or bowl first? (bat/bowl): ").lower()
    if choice == "bat":
        print("You are batting first.")
        user_runs = play_inning(True)
        print("Now you are bowling.")
        computer_runs = play_inning(False)
    elif choice == "bowl":
        print("You are bowling first.")
        computer_runs = play_inning(False)
        print("Now you are batting.")
        user_runs = play_inning(True)
    else:
        print("Invalid choice. Choose either 'bat' or 'bowl'.")
        return

    print(f"Your runs: {user_runs}")
    print(f"Computer's runs: {computer_runs}")
    if user_runs > computer_runs:
        print("You win!")
    elif user_runs < computer_runs:
        print("Computer wins!")
    else:
        print("It's a tie!")


play_cricket()
