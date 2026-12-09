import random
import time
from adafruit_circuitplayground import cp

score = 0

ranks = ["A", "2", "3", "4", "5", "6", "7",
         "8", "9", "10", "J", "Q", "K"]

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

def create_deck():
    deck = []

    for suit in suits:
        for rank in ranks:
            deck.append((rank, suit))

    random.shuffle(deck)
    return deck

def calculate_total(hand):
    total = 0
    aces = 0

    for rank, suit in hand:

        if rank == "A":
            aces += 1

        elif rank in ["J", "Q", "K"]:
            total += 10

        else:
            total += int(rank)

    total += aces

    while aces > 0 and total + 10 <= 21:
        total += 10
        aces -= 1
    return total


def draw_card(deck, hand, name):
    try:
        card = deck.pop()

        hand.append(card)

        print("" + name + " drew:", card[0], "of", card[1])
        print(name + " total:", calculate_total(hand))

        return True

    except (IndexError, TypeError):
        print("Error: No more cards available!")
        return False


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

    deck = create_deck()

    player_hand = []
    dealer_hand = []

    player_total = 0
    dealer_total = 0

    print("------------------------------")
    print("CIRCUIT PLAYGROUND TWENTY-ONE")
    print("------------------------------")

    print("A new 52-card deck has been created.")

    print("Your starting total:", player_total)
    print("Press Button A to HIT")
    print("Press Button B to STAY")

    player_busted = False
    player_won = False

    while True:

        choice = wait_for_button()

        if choice == "hit":

            if not draw_card(deck, player_hand, "Player"):
                break

            player_total = calculate_total(player_hand)

            if player_total > 21:
                print("YOU LOSE!")
                player_busted = True
                break

            elif player_total == 21:
                print("YOU WIN!")
                score += 2
                player_won = True
                break

        elif choice == "stay":
            print("You chose to stay.")
            break
    if not player_busted and not player_won:

        print("----- DEALER'S TURN -----")

        while dealer_total < 17:

            if not draw_card(deck, dealer_hand, "Dealer"):
                break

            dealer_total = calculate_total(dealer_hand)

            time.sleep(1)

        if dealer_total > 21:
            print("Dealer Loses! You win!")
            score += 1

        elif player_total > dealer_total:
            print("You win the round!")
            score += 1

        elif dealer_total > player_total:
            print("Dealer wins the round!")

        else:
            print("It's a tie!")

    # Display final results
    print("====== ROUND RESULTS ======")

    print("Your cards:", player_hand)
    print("Your total:", player_total)

    print("Dealer cards:", dealer_hand)
    print("Dealer total:", dealer_total)

    print("Your score:", score)

    print("===========================")

    print("Starting a new round...")
    time.sleep(3)

while True:

    try:
        play_round()

    except (ValueError, TypeError, IndexError) as error:
        print("Game error:", error)
        print("Starting a new round...")
        time.sleep(2)

    except Exception as error:
        print("Unexpected error:", error)
        print("Restarting the game...")
        time.sleep(2)
