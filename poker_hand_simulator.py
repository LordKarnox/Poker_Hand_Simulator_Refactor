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
    """Return the cards of a hand as one string, each followed by two spaces."""
    hand_text = ''
    for card in hand:
        hand_text += card + '  '
    return hand_text


deck = build_deck()

print("Welcome to the Poker Hand Simulator!")
player_name = input("What's your name? ").strip().title()
if not player_name:
    player_name = 'Player'

chips = STARTING_CHIPS
rounds_played = 0
hands_won = 0
hand_counts = {}
for hand_rank in HAND_RANKS:
    hand_counts[hand_rank] = 0
history = []
print(f"Good luck, {player_name}! You start with {chips} chips.")

active = True
while active:
    print("\n===== MAIN MENU =====")
    print("1. Deal a hand")
    print("2. View stats")
    print("3. Simulation mode")
    print("4. Quit")
    choice = input("Choose an option (1-4): ").strip()

    # The mode tells the dealing loop below what kind of deal to run.
    mode = ''
    if choice == '1':
        mode = 'play'
        bet = 0
        while bet < 1 or bet > chips:
            bet_text = input(f"Place your bet (1-{chips}): ").strip()
            if bet_text.isdigit():
                bet = int(bet_text)
            if bet < 1 or bet > chips:
                print(f"Please enter a whole number from 1 to {chips}.")

    elif choice == '2':
        print(f"\n===== STATS FOR {player_name.upper()} =====")
        print(f"Chips: {chips}")
        print(f"Rounds played: {rounds_played}")
        if rounds_played > 0:
            win_percent = hands_won / rounds_played * 100
            print(f"Hands won: {hands_won} ({win_percent:.1f}%)\n")
            for hand_rank, count in hand_counts.items():
                percent = count / rounds_played * 100
                print(f"{hand_rank:<16}{count:>5}  ({percent:.1f}%)")
            print(f"\nLast {HISTORY_TO_SHOW} hands:")
            for entry in history[-HISTORY_TO_SHOW:]:
                print(f"  {entry}")
        else:
            print("No hands dealt yet.")

    elif choice == '3':
        print("\n===== SIMULATION MODE =====")
        print("1. Deal N hands")
        print("2. Deal until a chosen hand")
        simulation_choice = input("Choose an option (1-2): ").strip()

        if simulation_choice == '1':
            mode = 'count'
            hand_goal = 0
            while hand_goal < 1 or hand_goal > SIMULATION_LIMIT:
                goal_text = input("How many hands? ").strip()
                if goal_text.isdigit():
                    hand_goal = int(goal_text)
                if hand_goal < 1 or hand_goal > SIMULATION_LIMIT:
                    print(f"Please enter a number from 1 to "
                          f"{SIMULATION_LIMIT}.")

        elif simulation_choice == '2':
            mode = 'until'
            print("Hands to choose from:")
            for hand_rank in HAND_RANKS:
                print(f"  {hand_rank}")
            target_rank = ''
            while not target_rank:
                answer = input("Deal until which hand? ").strip().lower()
                for hand_rank in HAND_RANKS:
                    if hand_rank.lower() == answer:
                        target_rank = hand_rank
                if not target_rank:
                    print("Please type one of the hand names above.")

        else:
            print("Invalid choice. Returning to the main menu.")

    elif choice == '4':
        active = False

    else:
        print("Invalid choice. Please enter a number from 1 to 4.")

    if mode:
        hands_dealt = 0
        simulation_counts = {}
        for hand_rank in HAND_RANKS:
            simulation_counts[hand_rank] = 0

        dealing = True
        while dealing:
            hand = deal_hand(deck)
            hands_dealt += 1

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
                hand_rank = 'Straight Flush'
            elif match_counts[0] == 4:
                hand_rank = 'Four of a Kind'
            elif match_counts == [3, 2]:
                hand_rank = 'Full House'
            elif is_flush:
                hand_rank = 'Flush'
            elif is_straight:
                hand_rank = 'Straight'
            elif match_counts[0] == 3:
                hand_rank = 'Three of a Kind'
            elif match_counts[:2] == [2, 2]:
                hand_rank = 'Two Pair'
            elif match_counts[0] == 2:
                hand_rank = 'Pair'
            else:
                hand_rank = 'High Card'

            if mode == 'play':
                dealing = False
            elif mode == 'count':
                simulation_counts[hand_rank] += 1
                if hands_dealt == hand_goal:
                    dealing = False
            elif mode == 'until':
                if hand_rank == target_rank:
                    dealing = False
                elif hands_dealt == SIMULATION_LIMIT:
                    dealing = False

        hand_text = format_hand(hand)

        if mode == 'play':
            print(f"Your hand: {hand_text}")
            winnings = bet * HAND_PAYOUTS[hand_rank]
            chips += winnings
            rounds_played += 1
            hand_counts[hand_rank] += 1
            history.append(f"Round {rounds_played}: {hand_text}-> "
                           f"{hand_rank} ({winnings} chips)")

            if winnings > 0:
                hands_won += 1
                print(f"{hand_rank}! You win {winnings} chips.")
            else:
                print(f"{hand_rank}. You lose {bet} chips.")
            print(f"Chips: {chips}")

            if chips == 0:
                print("You're out of chips!")
                play_again = input(f"Play again with {STARTING_CHIPS} "
                                   "chips? (y/n): ").strip().lower()
                if play_again == 'y':
                    chips = STARTING_CHIPS
                else:
                    active = False

        elif mode == 'count':
            print(f"\nResults from {hand_goal} hands:")
            for hand_rank, count in simulation_counts.items():
                percent = count / hand_goal * 100
                print(f"{hand_rank:<16}{count:>8}  ({percent:.3f}%)")

        elif mode == 'until':
            if hand_rank == target_rank:
                print(f"\nGot a {target_rank} after {hands_dealt} hands!")
                print(f"Hand: {hand_text}")
            else:
                print(f"\nNo {target_rank} in {SIMULATION_LIMIT} hands.")

print(f"\nThanks for playing, {player_name}! "
      f"You finished with {chips} chips.")
