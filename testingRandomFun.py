import random

class MassEffect:
    def __init__(self, chips, bet):
        self.chips = chips
        self.bet = bet
        self.game_tally = 0

    def start_round(self):
        self.game_tally = 0
        self.ran_num = random.randint(1, 8)
        self.game_tally += self.ran_num
        print("Your starting number is:", self.game_tally)

    def get_random_number1(self):
        self.ran_num = random.randint(1, 9)
        print("Number added:", self.ran_num)
        self.game_tally += self.ran_num
        print("New total:", self.game_tally)

    def get_random_number2(self):
        self.ran_num = random.randint(4, 8)
        print("Number added:", self.ran_num)
        self.game_tally += self.ran_num
        print("New total:", self.game_tally)

    def check_result(self):
        print(f"Final tally: {self.game_tally}")

        if self.game_tally > 21:
            print("You lose :(")
            self.chips -= self.bet

        elif self.game_tally == 21:
            print("You win!")
            self.chips += self.bet * 2

        elif 18 <= self.game_tally <= 20:
            print("You win!")
            self.chips += int(self.bet * 1.5)

        elif self.game_tally == 17:
            print("You kind of win :/")

        else:
            print("You lose :(")
            self.chips -= self.bet

        print(f"Chips remaining: {self.chips}")

        return self.chips >= self.bet


def main():
    print("*******************************************")
    print("Welcome to 21! You start with 500 chips.")
    print("Each round, you bet 100 chips.")
    print("Try to get as close to 21 as possible!")
    print("*******************************************")

    chips = 500
    bet = 100
    game = MassEffect(chips,bet)

    while game.chips >= game.bet:
        game.start_round()

        while True:
            while True:
                try:
                    choice = int(input("\nChoose: 1) 1-9 or 2) 4-8: "))
                    if choice == 1 or choice == 2:
                        break
                    else:
                        print("Invalid input. Please enter 1 or 2.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

            if choice == 1:
                game.get_random_number1()
            elif choice == 2:
                game.get_random_number2()

            if game.game_tally >= 21:
                break 

            cont = input("Would you like to draw again? (y/n): ").lower()
            #note to self: add input validation!!!! dont be lazy!!!!
            if cont == 1:
                game.get_random_number1()
            elif cont == 2:
                game.get_random_number2()
            elif cont != 'y':
                break

        can_continue = game.check_result()

        if not can_continue:
            print("You don't have enough chips to continue. Game over.")
            break

        play_again = input("\nPlay another round? (y/n): ").lower()
        if play_again != 'y':
            print(f"You leave with {game.chips} chips. Thanks for playing!")
            break


if __name__ == "__main__":
    main()