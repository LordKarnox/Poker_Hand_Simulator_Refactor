"""
Program: Poker Hand Simulator (Project 2 refactor)
Author: Boston Deevech
Date: December 15, 2026

Purpose: Deal 5-card poker hands from a shuffled 52-card deck, identify
each hand's rank, track chips and statistics across rounds, and keep
running until the user chooses to quit. Project 2 refactors the
Project 1 script into small functions without changing what it does.
"""

import random

SUITS = ('♠', '♥', '♦', '♣')
RANKS = ('2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A')
RANK_VALUES = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8,
    '9': 9, '10': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14,
}
HAND_RANKS = (
    'Straight Flush', 'Four of a Kind', 'Full House', 'Flush', 'Straight',
    'Three of a Kind', 'Two Pair', 'Pair', 'High Card',
)
# Chips won for every chip bet. A negative payout loses the bet.
HAND_PAYOUTS = {
    'Straight Flush': 50,
    'Four of a Kind': 25,
    'Full House': 9,
    'Flush': 6,
    'Straight': 4,
    'Three of a Kind': 3,
    'Two Pair': 2,
    'Pair': 1,
    'High Card': -1,
}
HAND_SIZE = 5
STARTING_CHIPS = 100
HISTORY_TO_SHOW = 5
SIMULATION_LIMIT = 1_000_000


def build_deck():
    """Return a list of all 52 cards, each a rank plus a suit like '10♥'."""
    deck = []
    for suit in SUITS:
        for rank in RANKS:
            deck.append(rank + suit)
    return deck


def deal_hand(deck):
    """Shuffle the deck and return the top HAND_SIZE cards as a new list."""
    random.shuffle(deck)
    return deck[:HAND_SIZE]


def format_hand(hand):
    """Return the hand as one string, with two spaces after each card."""
    hand_text = ''
    for card in hand:
        hand_text += card + '  '
    return hand_text


def rank_hand(hand):
    """Return the name of the best poker hand that these cards make."""
    rank_counts = {}
    suit_counts = {}
    values = []
    for card in hand:
        rank = card[:-1]
        suit = card[-1]
        rank_counts[rank] = rank_counts.get(rank, 0) + 1
        suit_counts[suit] = suit_counts.get(suit, 0) + 1
        values.append(RANK_VALUES[rank])
    values.sort()
    match_counts = sorted(rank_counts.values(), reverse=True)

    is_flush = len(suit_counts) == 1
    is_straight = False
    if len(rank_counts) == HAND_SIZE:
        if values[-1] - values[0] == HAND_SIZE - 1:
            is_straight = True
        # The ace also counts low, so A-2-3-4-5 is a straight.
        elif values == [2, 3, 4, 5, 14]:
            is_straight = True

    # Checked from best to worst so each hand gets its top rank.
    if is_straight and is_flush:
        return 'Straight Flush'
    if match_counts[0] == 4:
        return 'Four of a Kind'
    if match_counts == [3, 2]:
        return 'Full House'
    if is_flush:
        return 'Flush'
    if is_straight:
        return 'Straight'
    if match_counts[0] == 3:
        return 'Three of a Kind'
    if match_counts[:2] == [2, 2]:
        return 'Two Pair'
    if match_counts[0] == 2:
        return 'Pair'
    return 'High Card'


def get_number(prompt, low, high):
    """Ask until the user types a whole number from low to high; return it."""
    number = 0
    while number < low or number > high:
        text = input(prompt).strip()
        if text.isdigit():
            number = int(text)
        if number < low or number > high:
            print(f"Please enter a whole number from {low} to {high}.")
    return number


def new_player(name):
    """Return a dictionary holding a new player's chips and statistics."""
    hand_counts = {}
    for hand_rank in HAND_RANKS:
        hand_counts[hand_rank] = 0
    return {
        'name': name,
        'chips': STARTING_CHIPS,
        'rounds_played': 0,
        'hands_won': 0,
        'hand_counts': hand_counts,
        'history': [],
    }


def play_round(deck, player):
    """Take a bet, deal one hand and pay it out.

    Return False if the player runs out of chips and does not want to play
    again, otherwise True.
    """
    bet = get_number(f"Place your bet (1-{player['chips']}): ",
                     1, player['chips'])
    hand = deal_hand(deck)
    hand_rank = rank_hand(hand)
    hand_text = format_hand(hand)

    print(f"Your hand: {hand_text}")
    winnings = bet * HAND_PAYOUTS[hand_rank]
    player['chips'] += winnings
    player['rounds_played'] += 1
    player['hand_counts'][hand_rank] += 1
    player['history'].append(f"Round {player['rounds_played']}: {hand_text}"
                             f"-> {hand_rank} ({winnings} chips)")

    if winnings > 0:
        player['hands_won'] += 1
        print(f"{hand_rank}! You win {winnings} chips.")
    else:
        print(f"{hand_rank}. You lose {bet} chips.")
    print(f"Chips: {player['chips']}")

    if player['chips'] == 0:
        print("You're out of chips!")
        play_again = input(f"Play again with {STARTING_CHIPS} "
                           "chips? (y/n): ").strip().lower()
        if play_again != 'y':
            return False
        player['chips'] = STARTING_CHIPS
    return True


def show_stats(player):
    """Print the player's chips, win rate, hand counts and recent hands."""
    rounds_played = player['rounds_played']
    print(f"\n===== STATS FOR {player['name'].upper()} =====")
    print(f"Chips: {player['chips']}")
    print(f"Rounds played: {rounds_played}")
    if rounds_played == 0:
        print("No hands dealt yet.")
        return

    win_percent = player['hands_won'] / rounds_played * 100
    print(f"Hands won: {player['hands_won']} ({win_percent:.1f}%)\n")
    for hand_rank, count in player['hand_counts'].items():
        percent = count / rounds_played * 100
        print(f"{hand_rank:<16}{count:>5}  ({percent:.1f}%)")
    print(f"\nLast {HISTORY_TO_SHOW} hands:")
    for entry in player['history'][-HISTORY_TO_SHOW:]:
        print(f"  {entry}")


def simulate_hands(deck, hand_goal):
    """Deal hand_goal hands and print how often each hand came up."""
    simulation_counts = {}
    for hand_rank in HAND_RANKS:
        simulation_counts[hand_rank] = 0
    for _ in range(hand_goal):
        simulation_counts[rank_hand(deal_hand(deck))] += 1

    print(f"\nResults from {hand_goal} hands:")
    for hand_rank, count in simulation_counts.items():
        percent = count / hand_goal * 100
        print(f"{hand_rank:<16}{count:>8}  ({percent:.3f}%)")


def choose_hand_rank():
    """Ask the user to type one of the hand names, and return it."""
    print("Hands to choose from:")
    for hand_rank in HAND_RANKS:
        print(f"  {hand_rank}")
    while True:
        answer = input("Deal until which hand? ").strip().lower()
        for hand_rank in HAND_RANKS:
            if hand_rank.lower() == answer:
                return hand_rank
        print("Please type one of the hand names above.")


def deal_until(deck, target_rank):
    """Deal until target_rank comes up, then print how many hands it took."""
    for hands_dealt in range(1, SIMULATION_LIMIT + 1):
        hand = deal_hand(deck)
        if rank_hand(hand) == target_rank:
            print(f"\nGot a {target_rank} after {hands_dealt} hands!")
            print(f"Hand: {format_hand(hand)}")
            return
    print(f"\nNo {target_rank} in {SIMULATION_LIMIT} hands.")


def simulation_menu(deck):
    """Show the simulation menu and run the simulation the user picks."""
    print("\n===== SIMULATION MODE =====")
    print("1. Deal N hands")
    print("2. Deal until a chosen hand")
    simulation_choice = input("Choose an option (1-2): ").strip()
    if simulation_choice == '1':
        simulate_hands(deck, get_number("How many hands? ", 1,
                                        SIMULATION_LIMIT))
    elif simulation_choice == '2':
        deal_until(deck, choose_hand_rank())
    else:
        print("Invalid choice. Returning to the main menu.")


def show_menu():
    """Print the main menu and return the option the user types."""
    print("\n===== MAIN MENU =====")
    print("1. Deal a hand")
    print("2. View stats")
    print("3. Simulation mode")
    print("4. Quit")
    return input("Choose an option (1-4): ").strip()


def main():
    """Run the game until the user quits or runs out of chips."""
    deck = build_deck()

    print("Welcome to the Poker Hand Simulator!")
    player_name = input("What's your name? ").strip().title()
    if not player_name:
        player_name = 'Player'
    player = new_player(player_name)
    print(f"Good luck, {player['name']}! "
          f"You start with {player['chips']} chips.")

    active = True
    while active:
        choice = show_menu()
        if choice == '1':
            active = play_round(deck, player)
        elif choice == '2':
            show_stats(player)
        elif choice == '3':
            simulation_menu(deck)
        elif choice == '4':
            active = False
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

    print(f"\nThanks for playing, {player['name']}! "
          f"You finished with {player['chips']} chips.")


if __name__ == '__main__':
    main()
