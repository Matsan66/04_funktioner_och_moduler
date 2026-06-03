import deck_functions as df
import poker_functions as pf

def main():
    """
        Starts and controls the poker game
        1. Sets up the shuffled deck of cards
        2. Creates a players hand
        3. Lets the player know their hand
        4. Lets the player replace cards in their hand
        5. Presents the new players hand
        6. Lets the player play again
    """

    while True:

        print("\nPoker - 5 Card draw")

        # -------------------------------------------------
        # 1. SETUP GAME PARAMETERS
        # -------------------------------------------------

        deck_of_cards = df.create_deck()
        player_hand = df.create_player_hand(deck_of_cards)
        changed_cards = []

        # -------------------------------------------------
        # 2. CREATE INITIAL HAND AND PRESENT VALUE
        # -------------------------------------------------

        df.present_player_hand(player_hand)
        pf.determine_hand_value(player_hand)

        # -------------------------------------------------
        # 3. CHANGE OF PLAYERS CARDS
        # -------------------------------------------------
        while True:

            change_cards = input("\nVill du byta något kort (j/n): ").lower().strip()

            if change_cards == "j":

                ask_cards_to_change = input("Vilka kort vill du byta? (1-5, mellanslag): ")
                print()

                try:
                    cards_to_change = [int(x) for x in ask_cards_to_change.split()]
                except ValueError:
                    print("Skriv bara siffror!")
                    continue

                for card in cards_to_change:

                    if 1 <= card <= 5:

                        if card not in changed_cards:
                            changed_cards.append(card)
                            pf.change_card(deck_of_cards, card, player_hand)
                        else:
                            print(f"Kort {card} är redan bytt")

                    else:
                        print(f"{card} är ogiltigt")

                break  # terminate change card loop

            elif change_cards == "n":
                break  # också viktigt

            else:
                print("Svara bara j eller n")

        # -------------------------------------------------
        # 4. PESENT FINAL HAND AND VALUE
        # -------------------------------------------------
        df.present_player_hand(player_hand)
        pf.determine_hand_value(player_hand)

        # -------------------------------------------------
        # 5. PLAY AGAIN CONTROL
        # -------------------------------------------------
        play_again = input("\nVill du spela igen (j/n)? ").lower().strip()

        if play_again == "n":
            print("\nTack för att du spelade!")
            break












if __name__ == "__main__":
    main()
