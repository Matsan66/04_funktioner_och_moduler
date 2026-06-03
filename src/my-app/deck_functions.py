from random import shuffle

def create_deck():
    """
    Creates, shuffles and returns a deck of cards
    :return: deck
    """
    colors = ["Hjärter", "Klöver", "Spader", "Ruter"]
    values = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "knekt","dam", "kung", "ess"]
    deck_of_cards = [f"{c} {v}" for c in colors for v in values] # Create a card for each color + value combination
    shuffle(deck_of_cards)

    return deck_of_cards

# ---------------------------------------------------------

def draw_card(deck_of_cards):
    """
    Draws a card from the deck of cards and extracts the card integer value
    :param deck_of_cards: list of remaining cards in deck
    :return: card_value, drawn_card
    """
    drawn_card = deck_of_cards.pop()
    text_value = drawn_card.split(" ")[1]
    if text_value == "ess":
        text_value = "14"
    elif text_value == "kung":
        text_value = "13"
    elif text_value == "dam":
        text_value = "12"
    elif text_value == "knekt":
        text_value = "11"

    card_value = int(text_value)

    return card_value, drawn_card

# ---------------------------------------------------------

def create_player_hand(deck_of_cards):
    """
    Creates a player hand of five cards
    :param deck_of_cards: A shuffled deck of cards
    :return: player_hand
    """
    player_hand = []
    for i in range(5):
        player_hand.append(draw_card(deck_of_cards))

    return player_hand

def present_player_hand(player_hand):
    """
       Prints out players poker hand in a unified way
       :param player_hand:
       """
    present_string = ""

    for i in range(len(player_hand)):
        present_string += f"{player_hand[i][1]}  |  "

    frame_width = len(present_string) + 1

    print()
    print("Din hand".center(frame_width))
    print("*" * frame_width)
    print("|  ", end = "")
    print(present_string)
    print("*" * frame_width)

