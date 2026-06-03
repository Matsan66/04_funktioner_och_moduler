import deck_functions as df
from collections import Counter

def compare_two_cards(card_one_value, card_two_value):
    """
    Compares two cards to decide if they have the same value
    :param card_one_value: Card one value
    :param card_two_value: Card two value
    :return: True/ False : If the two cards have the same value
    """
    print(f"\nComparing {card_one_value[1]} and {card_two_value[1]}")

    if card_one_value[0] == card_two_value[0]:
        return True
    else:
        return False

# ---------------------------------------------------------

def change_card(deck_of_cards, card_to_change, player_hand):
    """
    Replaces a selcted card from players hand with a new from the deck of cards
    :param deck_of_cards: The remaining deck of cards
    :param card_to_change: The card selected to change
    :param player_hand: The current players hand
    :return:
    """
    new_card_value, new_card =  df.draw_card(deck_of_cards)
    player_hand[card_to_change - 1] = (new_card_value, new_card)

# ---------------------------------------------------------

def determine_hand_value(player_hand):
    """
    Determines value of the hand value of a player from the highest value perspective.
    Prints the result.
    :param player_hand: The players hand
    """

    numbers = [card[0] for card in player_hand]

    counts = Counter(numbers)

    if  is_royal_flush(player_hand):
        print("Du har en royal straight flush!")

    elif  is_straight_flush(player_hand):
        print("Du har en straight flush!")

    elif 4 in counts.values():
        print("Du har fyrtal!")

    elif is_full_house(player_hand):
        print("Du har kåk!")

    elif is_flush(player_hand):
        print("Du har Färg!")

    elif is_straight(player_hand):
        print("Du har Stege!")

    elif 3 in counts.values():
        print("Du har triss!")

    elif list(counts.values()).count(2) == 2:
        print("Du har två par!")

    elif 2 in counts.values():
        print("Du har ett par!")
    else:
        print("Din hand innehåller inget av värde!")

# ---------------------------------------------------------

def is_flush(player_hand):
    """
    Checks if the player has a flush hand, all cards in same color
    :param player_hand:
    :return: True/ False
    """
    suits = [card[1].split()[0] for card in player_hand]
    return len(set(suits)) == 1 # Remove doubles and check if one remain

# ---------------------------------------------------------

def is_straight(player_hand):
    """
        Checks if the player has a flush hand, all cards values in a sequence
        :param player_hand:
        :return: True/ False
        """
    values = sorted([card[0] for card in player_hand])

    return values == list(range(values[0], values[0] + 5))

# ---------------------------------------------------------

def is_full_house(player_hand):
    """
        Checks if the player has a full house, three of a kind plus a pair
        :param player_hand:
        :return: True/ False
    """
    values = [card[0] for card in player_hand]  # eller card[0] beroende på din struktur
    counts = Counter(values)

    return sorted(counts.values()) == [2, 3]

# ---------------------------------------------------------

def is_straight_flush(player_hand):
    """
        Checks if the player has a straight flush, all card in sequence in same color
        :param player_hand:
        :return: True/ False
    """
    return is_flush(player_hand) and is_straight(player_hand)

def is_royal_flush(player_hand):
    """
        Checks if the player has a royal straight flush, cards 10, knight, queen, king and ace in same color
        :param player_hand:
        :return: True/ False
        """
    values = sorted(card[0] for card in player_hand)
    suits = [card[1].split()[0] for card in player_hand]

    # ---------------------------------------------------------

    return (
        len(set(suits)) == 1 and
        values == [10, 11, 12, 13, 14]
    )