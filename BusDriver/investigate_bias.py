"""
Investigate why the perfect run (5 guesses) is so common.
This seems suspicious - we should have ~3% perfect runs if each guess is 50/50,
but we're seeing 20%!
"""
import random
from collections import Counter
from busdriver import new_deck, draw_card, RANKS, compare_cards

def test_guess_accuracy():
	"""
	Test the actual success rate of guesses in different scenarios.
	"""
	print("=" * 80)
	print("INVESTIGATING GUESS ACCURACY")
	print("=" * 80)
	print()

	AVG_RANK = sum(RANKS) / len(RANKS)  # Should be 8.0
	print(f"Average rank: {AVG_RANK}")
	print()

	# Test 1: Blind guesses on initial positions
	print("TEST 1: Blind Guesses (comparing base card to average)")
	print("-" * 80)

	num_tests = 10000
	correct_count = 0

	for _ in range(num_tests):
		deck = new_deck()
		base = draw_card(deck)

		# Make guess based on average (same as in the game)
		if base > AVG_RANK:
			guess = "higher"
		elif base < AVG_RANK:
			guess = "lower"
		else:
			guess = random.choice(["higher", "lower"])

		# Draw card
		drawn = draw_card(deck)

		# Check if correct
		is_correct = compare_cards(base, drawn, guess)
		if is_correct:
			correct_count += 1

	success_rate = correct_count / num_tests
	print(f"Success rate over {num_tests} blind guesses: {success_rate:.1%}")
	print(f"Expected if fair: ~50%")
	print()

	# Test 2: What's the problem?
	print("TEST 2: Understanding the bias")
	print("-" * 80)
	print()

	# Let's check the distribution of cards relative to average
	print(f"Deck composition (average rank = {AVG_RANK}):")
	below_avg = sum(1 for r in RANKS if r < AVG_RANK) * 4  # 2,3,4,5,6,7 = 6 ranks * 4 = 24 cards
	above_avg = sum(1 for r in RANKS if r > AVG_RANK) * 4  # 9,10,11,12,13,14 = 6 ranks * 4 = 24 cards
	equal_avg = sum(1 for r in RANKS if r == AVG_RANK) * 4  # 8 = 1 rank * 4 = 4 cards

	print(f"  Cards below average (2-7): {below_avg}")
	print(f"  Cards equal to average (8): {equal_avg}")
	print(f"  Cards above average (9-14): {above_avg}")
	print()

	# Wait, the average is 8.0, but there's no rank 8.0!
	# The actual average of the RANKS is...
	actual_avg = sum(RANKS) / len(RANKS)
	print(f"Average of RANKS (2-14): {actual_avg}")
	print(f"RANKS list: {RANKS}")
	print()

	# So the strategy is:
	# - If base < 8: guess higher
	# - If base > 8: guess lower
	# - If base == 8: random

	print("Strategy being used:")
	print("  Base < 8.0: guess 'higher'")
	print("  Base > 8.0: guess 'lower'")
	print("  Base = 8.0: guess random")
	print()

	# But wait - there's no card with rank 8.0!
	# So every card is either < 8 or > 8
	# Ranks: 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14

	print("OH WAIT! Let me check the RANKS list again...")
	print(f"RANKS = {RANKS}")
	print()

	# The ranks are 2-14, which means:
	# 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 (13 values)
	# Average = (2+3+...+14) / 13 = 104/13 = 8.0

	# So cards 2-7 are below average (6 ranks)
	# Card 8 is exactly average (1 rank)
	# Cards 9-14 are above average (6 ranks)

	# This is balanced! So why the high success rate?

	# Test 3: Maybe it's the card counting logic?
	print("TEST 3: Does the comparison logic have a bug?")
	print("-" * 80)
	print()

	# Let's manually trace through what happens
	print("When base = 6 (below avg 8.0):")
	print("  Strategy: guess 'higher'")
	print("  This is correct if drawn > 6")
	print()

	# From a 52-card deck with base=6 removed:
	# Cards that would make "higher" correct: 7, 8, 9, 10, 11, 12, 13, 14
	# That's 8 ranks, but we need to account for the fact that one 6 is already drawn
	# Remaining deck has 51 cards

	# Let's simulate this
	test_base = 6
	higher_wins = 0
	total_tests = 10000

	for _ in range(total_tests):
		deck = new_deck()
		# Remove one instance of base card (simulating it being drawn as base)
		if test_base in deck:
			deck.remove(test_base)

		drawn = draw_card(deck)
		if drawn > test_base:
			higher_wins += 1

	print(f"When base=6, guessing 'higher' wins: {higher_wins/total_tests:.1%}")
	print()

	# Test 4: Check if there's an issue with the compare_cards function
	print("TEST 4: Testing compare_cards function")
	print("-" * 80)
	print()

	# Test some specific cases
	test_cases = [
		(5, 10, "higher", True),   # Should be True: 10 > 5 and we guessed higher
		(5, 10, "lower", False),   # Should be False: 10 > 5 but we guessed lower
		(10, 5, "higher", False),  # Should be False: 5 < 10 but we guessed higher
		(10, 5, "lower", True),    # Should be True: 5 < 10 and we guessed lower
		(8, 8, "higher", False),   # Should be False: equal cards
		(8, 8, "lower", False),    # Should be False: equal cards
	]

	print("Testing compare_cards logic:")
	all_correct = True
	for base, drawn, guess, expected in test_cases:
		result = compare_cards(base, drawn, guess)
		status = "✓" if result == expected else "✗ BUG!"
		print(f"  compare_cards({base}, {drawn}, '{guess}') = {result} (expected {expected}) {status}")
		if result != expected:
			all_correct = False

	print()
	if all_correct:
		print("compare_cards function appears correct!")
	else:
		print("BUG FOUND in compare_cards function!")
	print()

	# Test 5: Simulate actual game scenarios
	print("TEST 5: Simulating perfect runs")
	print("-" * 80)
	print()

	perfect_runs = 0
	total_games = 10000

	for _ in range(total_games):
		deck = new_deck()
		base_cards = [draw_card(deck) for _ in range(5)]

		# Try to complete a perfect run
		success = True
		for base in base_cards:
			# Make guess
			if base > AVG_RANK:
				guess = "lower"
			elif base < AVG_RANK:
				guess = "higher"
			else:
				guess = random.choice(["higher", "lower"])

			# Draw card
			drawn = draw_card(deck)

			# Check if correct
			if not compare_cards(base, drawn, guess):
				success = False
				break

		if success:
			perfect_runs += 1

	print(f"Perfect runs: {perfect_runs}/{total_games} = {perfect_runs/total_games:.1%}")
	print(f"Expected if 50% per guess: (0.5)^5 = {0.5**5:.1%}")
	print()

	# Test 6: Check the actual win rate per guess position
	print("TEST 6: Win rate by position")
	print("-" * 80)
	print()

	positions = ['A', 'B', 'C', 'D', 'E']
	for pos_idx in range(5):
		wins = 0
		total = 10000

		for _ in range(total):
			deck = new_deck()
			# Draw pos_idx base cards first
			for _ in range(pos_idx):
				draw_card(deck)

			base = draw_card(deck)

			# Make guess
			if base > AVG_RANK:
				guess = "lower"
			elif base < AVG_RANK:
				guess = "higher"
			else:
				guess = random.choice(["higher", "lower"])

			drawn = draw_card(deck)
			if compare_cards(base, drawn, guess):
				wins += 1

		print(f"  Position {positions[pos_idx]}: {wins/total:.1%} success rate")

	print()

if __name__ == "__main__":
	test_guess_accuracy()
