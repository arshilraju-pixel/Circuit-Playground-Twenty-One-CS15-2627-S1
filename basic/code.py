import random
import time
from adafruit_circuitplayground import cp

score = 0

def wait_for_button():
    while True:
        if cp.button_a:
            while cp.button_a or cp.button_b:
                time.sleep(0.05)
            return "hit"

        if cp.button_b:
            while cp.button_a or cp.button_b:
                time.sleep(0.05)
            return "stay"
        time.sleep(0.05)


def play_round():
    global score

    player_total = 0
    dealer_total = 0

    print("======================")
    print("CIRCUIT PLAYGROUND")
    print("    TWENTY-ONE    ")
    print("======================")
    print("Your starting total:", player_total)
    print("Press Button A to HIT")
    print("Press Button B to STAY")

    while True:
        choice = wait_for_button()

        if choice == "hit":
            card = random.randint(1, 10)
            player_total += card

            print("You drew:", card)
            print("Your total:", player_total)

            if player_total > 21:
                print("BUST! You lose this round.")
                break

            elif player_total == 21:
                print("EXACTLY 21! YOU WIN!")
                score += 2
                break

        elif choice == "stay":
            print("You chose to stay.")
            break
    if player_total < 21:
        print("---- DEALER'S TURN -----")

        while dealer_total < 17:
            card = random.randint(1, 10)
            dealer_total += card

            print("Dealer drew:", card)
            print("Dealer total:", dealer_total)

            time.sleep(1)
        if dealer_total > 21:
            print("Dealer busts! You win!")
            score += 1

        elif player_total > dealer_total:
            print("You win the round!")
            score += 1

        elif dealer_total > player_total:
            print("Dealer wins the round!")

        else:
            print("It's a tie!")

    print("====== ROUND RESULTS ======")
    print("Your total:", player_total)
    print("Dealer total:", dealer_total)
    print("Your score:", score)
    print("===========================")

    print("Starting a new round...")
    time.sleep(3)

while True:
    try:
        play_round()

    except Exception as error:
        print("An unexpected error occurred:", error)
        print("Restarting the round!"
              "")
        time.sleep(2)
