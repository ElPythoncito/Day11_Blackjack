from art import logo
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

user_cards = []
computer_cards = []


# ----------------------------------------------------------------------------- Functions Pythoncito

def current_score(card_list):
    """This function calculates the current score"""
    score = 0
    for card in card_list:
        score += card
    return score


def get_another_card_user():
    """This function adds one more card to the list"""
    user_cards.append(random.choice(cards))


# -------------------------------------------------------------------------- 2 random cards for user and computer
again_blackjack = False

while not again_blackjack:

    for i in range(2):
        user_cards.append(random.choice(cards))

    for i in range(2):
        computer_cards.append(random.choice(cards))

    print(logo)

    print(user_cards)  # ----------------------------------Delete
    print(computer_cards)  # ------------------------------Delete
    print("\n")

    u_score = current_score(user_cards)

    print(f"Your cards: {user_cards}. Your current score is: {u_score}")
    print(f"Computer's first card: {computer_cards[0]}")

    # -------------------------------------------------------------------------While to get another card
    user_not_hit = False

    while not user_not_hit:
        user_decision = input("\nType 'y' to get another card or 'n' to pass: ").lower()

        if user_decision == "y":
            get_another_card_user()
            u_score = current_score(user_cards)
            print(f"Your cards: {user_cards}. Your current score is: {u_score}.")
            print(f"Computer's first card: {computer_cards[0]}")
            if u_score >= 21:
                user_not_hit = True
        else:
            user_not_hit = True

    # -------------------------------------------------------------------------- While Computer
    computer_not_hit = False
    computer_score = 0

    while not computer_not_hit:
        computer_score = current_score(computer_cards)
        if computer_score < 17:
            computer_cards.append(random.choice(cards))
        else:
            computer_not_hit = True

    # ----------------------------------------------------------------------------- Who is the winner
    if u_score > 21:
        if u_score > computer_score:
            print(f"Your final hand: {user_cards}, final score {u_score}.")
            print(f"Computer's final hand: {computer_cards}, final score {computer_score}.")
            print(f"\nYou lose 👎👎👎.")

    if u_score <= 21:
        if u_score > computer_score:
            print(f"Your final hand: {user_cards}, final score {u_score}.")
            print(f"Computer's final hand: {computer_cards}, final score {computer_score}.")
            print("\nYou win 🎊🎊🎊🏆🏆🏆.")
        elif u_score == computer_score:
            print(f"Your final hand: {user_cards}, final score {u_score}.")
            print(f"Computer's final hand: {computer_cards}, final score {computer_score}.")
            print("\nDraw 😪😪😪")
        elif u_score < computer_score and computer_score <= 21:
            print(f"Your final hand: {user_cards}, final score {u_score}.")
            print(f"Computer's final hand: {computer_cards}, final score {computer_score}.")
            print(f"\nYou lose 👎👎👎.")
        elif u_score < computer_score and computer_score > 21:
            print(f"Your final hand: {user_cards}, final score {u_score}.")
            print(f"Computer's final hand: {computer_cards}, final score {computer_score}.")
            print("\nYou win 🎊🎊🎊🏆🏆🏆.")

    again = input("\n👀👀👀👀👀 Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    if again == "y":
        print("\n" * 200)
        user_cards = []
        computer_cards = []
        u_score = 0
        computer_score = 0
    elif again == "n":
        again_blackjack = True
