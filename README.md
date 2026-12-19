# Poker Hand Simulator: Refactor (Project 2)

**Video demo:** [Watch on YouTube](https://youtu.be/CwXgzEECBXo) · [Download the video](media/demo_video.mp4)

**Slide deck:** [View the slides (PDF)](media/slides.pdf)

This is Project 2: my [Project 1 Poker Hand Simulator](https://github.com/LordKarnox/Poker_Hand_Simulator)
refactored into small functions. The game plays exactly the same way. Only
the structure of the code changed.

## How to Run

You need Python 3.8 or newer. No extra packages are required.

```bash
python poker_hand_simulator.py
```

## What the Program Does

- **Deal a hand:** bet chips (you start with 100), see your 5 cards, and win
  or lose chips based on the payout table. If you run out of chips you can
  play again with a fresh 100.
- **View stats:** chips, rounds played, win percentage, how many times each
  hand has come up, and your last 5 hands.
- **Simulation mode:** deal any number of hands at once to see how often
  each hand appears, or keep dealing until a chosen hand shows up.

## What Changed in the Refactor

Project 1 was one long script. Project 2 splits it into functions that each
do one job, and `main()` ties them together.

| Function | Job |
|----------|-----|
| `build_deck()` | Return the 52 cards |
| `deal_hand(deck)` | Shuffle and return the top 5 cards |
| `format_hand(hand)` | Turn a hand into text for printing |
| `rank_hand(hand)` | Return the best hand name, like `'Full House'` |
| `get_number(prompt, low, high)` | Ask until a whole number in range is typed |
| `new_player(name)` | Return a dictionary of chips and stats |
| `play_round(deck, player)` | Bet, deal, pay out and record one hand |
| `show_stats(player)` | Print chips, win rate, hand counts and history |
| `simulate_hands(deck, hand_goal)` | Deal many hands and print the results |
| `choose_hand_rank()` | Ask which hand to deal until |
| `deal_until(deck, target_rank)` | Deal until that hand comes up |
| `simulation_menu(deck)` | Run the simulation the user picks |
| `show_menu()` | Print the main menu and return the choice |
| `main()` | Run the game until the user quits |

The main improvements:

- **One shared dealing loop is gone.** Project 1 used one `while` loop and
  a `mode` variable (`'play'`, `'count'`, `'until'`) for every kind of deal.
  Now each kind of deal is its own short function.
- **No repeated input checking.** The bet and the number of hands both use
  `get_number()`, instead of two copies of the same `while` loop.
- **Player state in one place.** Chips, wins, hand counts and history live
  in one `player` dictionary that is passed to the functions that need it.
- **Ranking can be reused and tested.** `rank_hand()` takes any 5 cards and
  returns a name, so it can be checked on its own. Importing the file no
  longer starts the game, because `main()` only runs when the file is run.

Each step of the refactor was checked by running the old and new versions
with the same inputs and random seed. The output matched every time, except
for one error message: both number prompts now say "Please enter a whole
number from 1 to ...".

## Payout Table

| Hand            | Payout per chip bet |
|-----------------|---------------------|
| Straight Flush  | 50 |
| Four of a Kind  | 25 |
| Full House      | 9 |
| Flush           | 6 |
| Straight        | 4 |
| Three of a Kind | 3 |
| Two Pair        | 2 |
| Pair            | 1 |
| High Card       | lose the bet |
