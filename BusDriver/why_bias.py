"""
Why is the success rate ~73% instead of 50%?
"""
from busdriver import RANKS

def analyze_why_bias():
	print("=" * 80)
	print("WHY IS THE SUCCESS RATE 73% INSTEAD OF 50%?")
	print("=" * 80)
	print()

	AVG_RANK = sum(RANKS) / len(RANKS)  # 8.0

	print(f"Average rank: {AVG_RANK}")
	print(f"Ranks: {RANKS}")
	print()

	# Let's think about this carefully
	print("THE PROBLEM:")
	print("-" * 80)
	print()
	print("The strategy compares the base card to the AVERAGE (8.0), but this")
	print("creates a bias because we're not guessing against the average,")
	print("we're guessing against the MEDIAN of the REMAINING deck!")
	print()

	print("Example: base card = 6")
	print("  - We guess 'higher' because 6 < 8.0")
	print("  - After removing one 6, remaining deck has 51 cards")
	print("  - Cards in remaining deck:")
	print()

	# Count cards in remaining deck when base = 6
	base = 6
	remaining_deck = []
	for rank in RANKS:
		if rank == base:
			remaining_deck.extend([rank] * 3)  # Only 3 sixes left
		else:
			remaining_deck.extend([rank] * 4)  # All 4 of other ranks

	print(f"    Total cards: {len(remaining_deck)}")
	print()

	# Count how many would make "higher" win
	higher_than_base = [c for c in remaining_deck if c > base]
	lower_than_base = [c for c in remaining_deck if c < base]
	equal_to_base = [c for c in remaining_deck if c == base]

	print(f"    Cards > 6: {len(higher_than_base)} cards")
	print(f"    Cards < 6: {len(lower_than_base)} cards")
	print(f"    Cards = 6: {len(equal_to_base)} cards")
	print()

	prob_higher = len(higher_than_base) / len(remaining_deck)
	print(f"    Probability that drawn card > 6: {prob_higher:.1%}")
	print()

	print("WHY IS IT 73%?")
	print("-" * 80)
	print()
	print("Because the strategy is OPTIMAL for the actual card distribution!")
	print()
	print("When base < 8:")
	print("  - There are MORE high cards (9-14) than low cards (2-7) in the remaining deck")
	print("  - So guessing 'higher' has >50% chance of winning")
	print()
	print("When base > 8:")
	print("  - There are MORE low cards (2-7) than high cards (9-14) in the remaining deck")
	print("  - So guessing 'lower' has >50% chance of winning")
	print()

	print("Let's verify this across all possible base cards:")
	print("-" * 80)
	print()

	print(f"{'Base':>4} | {'Guess':>8} | {'Win if':>10} | {'# Cards':>8} | {'Probability':>11}")
	print("-" * 80)

	for base in RANKS:
		# Determine guess
		if base < AVG_RANK:
			guess = "higher"
			win_condition = f"> {base}"
		elif base > AVG_RANK:
			guess = "lower"
			win_condition = f"< {base}"
		else:
			guess = "random"
			win_condition = "varies"

		# Count cards in remaining deck
		remaining = []
		for rank in RANKS:
			if rank == base:
				remaining.extend([rank] * 3)
			else:
				remaining.extend([rank] * 4)

		# Count winning cards
		if guess == "higher":
			winning_cards = [c for c in remaining if c > base]
		elif guess == "lower":
			winning_cards = [c for c in remaining if c < base]
		else:
			winning_cards = []

		if guess != "random":
			prob = len(winning_cards) / len(remaining) if remaining else 0
			print(f"{base:4} | {guess:>8} | {win_condition:>10} | {len(winning_cards):>8} | {prob:>10.1%}")
		else:
			print(f"{base:4} | {guess:>8} | {win_condition:>10} | {'N/A':>8} | {'~50%':>11}")

	print()
	print("=" * 80)
	print("CONCLUSION")
	print("=" * 80)
	print()
	print("The 'compare to average' strategy is actually BETTER than random!")
	print("It exploits the card distribution to achieve ~73% win rate on blind guesses.")
	print()
	print("This is NOT a bug - it's a feature of optimal play!")
	print()
	print("The high success rate on perfect runs (20% instead of 3%) is because")
	print("each blind guess has ~73% success rate, not 50%:")
	print(f"  0.73^5 = {0.73**5:.1%}")
	print()
	print("This matches the observed ~20% perfect run rate!")
	print()

if __name__ == "__main__":
	analyze_why_bias()
