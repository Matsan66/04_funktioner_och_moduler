from random import shuffle
import time

def create_deck():
    """
    Creates, shuffles and returns a deck of cards
    :return: deck
    """
    colors = ["Hjärter", "Klöver", "Spader", "Ruter"]
    values = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "knekt","dam", "kung", "ess"]
    deck = [f"{c} {v}" for c in colors for v in values] # Create a card for each color + value combination
    shuffle(deck)

    return deck

# ---------------------------------------------------------

def draw_card(deck_of_cards):
    """
    Draws a card from the deck of cards
    :param deck_of_cards: list of remaining cards in deck
    :return: card_value, played_card
    """
    played_card = deck_of_cards.pop()
    text_value = played_card.split(" ")[1]
    card_value = convert_card(text_value)

    return card_value, played_card

# ---------------------------------------------------------

def convert_card(played_card):
    """
    Converts cards values into interger values and converts dressed cards into integers
    :param played_card
    :return: played_card
    """
    if played_card == "ess":
        return 14
    elif played_card == "kung":
        return 13
    elif played_card == "dam":
        return 12
    elif played_card == "knekt":
        return 11
    else:
        return int(played_card)

# ---------------------------------------------------------

def check_result(hand_sum):
    """
    Checks sum of hand is below or equal to 21
    :param hand_sum: total value of player's hand
    :return: True/ False
    """
    return hand_sum <= 21

# ---------------------------------------------------------

def player_play(deck_of_cards):
    """
    Handles player's turn: draws cards, updates score and checks for bust.
    :param deck_of_cards:
    :return:  player_sum
    """
    player_sum = 0

    player_card_value, player_card = draw_card(deck_of_cards)
    player_sum += player_card_value
    beautify_printouts(f"*** Du drog {player_card} och har nu {player_sum} poäng ***")

    while True:

        if player_sum >= 21:
            return player_sum

        draw_card_chooice = input("\n*** Vill du dra ett nytt kort (j/n)? ***\n").lower().strip()

        if draw_card_chooice == "j":
            player_card_value, player_card = draw_card(deck_of_cards)
            player_sum += player_card_value
            beautify_printouts(f"*** Du drog {player_card} och har nu {player_sum} poäng ***")

        else:
            break

    return player_sum

# ---------------------------------------------------------

def computer_play(deck_of_cards):
    """
        Controls the play round of the computer.
        :param deck_of_cards:
        :return:  computer_sum
        """
    computer_sum = 0
    beautify_printouts("Datorn spelar...")
    while computer_sum < 17: # Computer must draw until at least 17 (casino rule)
        computer_card_value, computer_card = draw_card(deck_of_cards)
        computer_sum += computer_card_value
        beautify_printouts(f"*** Datorn drog {computer_card} och har nu {computer_sum} poäng ***")
        time.sleep(2)

    return computer_sum

# ---------------------------------------------------------

def decide_winner(player_sum, computer_sum):
    """
    Decide if player or computer wins
    :param player_sum:
    :param computer_sum:
    :return: winner, reason
    """

    if player_sum > 21:
        return "Datorn", "Du blev tjock (över 21)"

    if computer_sum > 21:
        return "Du", "Datorn blev tjock (över 21)"

    if computer_sum > player_sum:
        return "Datorn", "Datorn har högre poäng"

    if player_sum > computer_sum:
        return "Du", "Du har högre poäng"

    # House rule: computer wins ties
    return "Datorn", "Oavgjort"

# ---------------------------------------------------------

def beautify_printouts(*number_of_lines):
    """
    Designs and prints out game information in a unified way
    :param number_of_lines:
    """
    width = max(len(line) for line in number_of_lines) + 8

    print()
    print("*" * (width + 6))
    for line in number_of_lines:
        print("***" + line.center(width) + "***")
    print("*" * (width + 6))

# ---------------------------------------------------------

def play_again():
    while True:
        answer = input("\nVill du spela igen (j/n)? ").lower().strip()

        if answer == "j":
            return
        elif answer == "n":
            beautify_printouts("Tack för att du spelade!")
            exit()

#---------------------------------------------------------------------------------------

def main():
    while True:
        print("\n*********************************")
        print("*              21               *")
        print("*********************************")

        deck_of_cards = create_deck()

        input("\n*** Tryck Enter för att starta spelet... ***\n")

        # ---------------------------------------------------------
        # 1. PLAYER TURN
        # ---------------------------------------------------------
        player_sum = player_play(deck_of_cards)

        if player_sum > 21:
            beautify_printouts(
                f"Du fick {player_sum} poäng och är tjock.",
                "Game Over!"
            )
            play_again()
            continue # Start over while-loop

        if player_sum == 21:
            beautify_printouts(
                f"Du fick 21!",
                "Grattis! Du vann."
            )
            play_again()
            continue # Start over while-loop

        # ---------------------------------------------------------
        # 2. COMPUTER TURN
        # ---------------------------------------------------------
        computer_sum = computer_play(deck_of_cards)

        # ---------------------------------------------------------
        # 3. RESULT
        # ---------------------------------------------------------

        winner, reason = decide_winner(player_sum, computer_sum)

        if winner == "Du":
            beautify_printouts(f"Du vann!", reason)

        elif winner == "Datorn":
            beautify_printouts("Datorn vann!", reason)


        play_again()



if __name__ == "__main__":
    main()