import random
from multiprocessing import Pool
import os
from statistics import median

try:
	import matplotlib.pyplot as plt
	HAS_MATPLOTLIB = True
except ImportError:
	HAS_MATPLOTLIB = False
	plt = None  # type: ignore

# Card ranks: 2-14 (where 14 = Ace)
RANKS = list(range(2, 15))

def new_deck():
	"""Create a standard 52-card deck, shuffled."""
	deck = []
	for r in RANKS:
		deck.extend([r] * 4)
	random.shuffle(deck)
	return deck

def draw_card(deck):
	"""Draw and remove the top card from the deck."""
	if not deck:
		return None  # Return None if deck is empty
	return deck.pop(0)

def refill_deck(top):
	"""
	Refill the deck with a fresh 52-card deck, excluding the current top cards.
	Returns the new deck with top cards removed.
	"""
	deck = new_deck()
	# Remove top cards from the new deck (one of each rank)
	for card in top:
		if card is not None and card in deck:
			deck.remove(card)
	return deck

def compare_cards(a, b, guess):
	"""
	Compare two cards and evaluate if the guess is correct.
	Returns True if guess is correct, False otherwise.
	If a == b, returns False (automatic failure).
	"""
	if a == b:
		return False
	if guess == "higher":
		return b > a
	else:  # guess == "lower"
		return b < a

def blind_guess_step(deck, base, top, pos, count_cards=False, verbose=False):
	"""
	Blind Guess Step: Called when top[pos] is None (empty).

	This happens when the player reaches a position whose top card has not been created yet.

	IMPORTANT: The player guesses BEFORE seeing the base card (it's face-down)!

	Returns: (new_pos, guess_count, top_updated, deck_updated, restarts)
	- new_pos: updated position (pos+1 if correct, 0 if wrong)
	- guess_count: 1 (one guess was made)
	- top_updated: list with the new top card placed at position pos
	- deck_updated: potentially refilled deck if it ran out
	- restarts: 1 if wrong (restart), 0 if correct
	"""
	# BLIND GUESS - player doesn't know the base card yet!
	# Just make a random guess (or could use strategy based on position, but truly blind)
	guess = random.choice(["higher", "lower"])

	# Draw the guess card G
	G = draw_card(deck)
	if G is None:
		# Deck empty - refill it
		deck = refill_deck(top)
		G = draw_card(deck)
		if G is None:
			# Still empty after refill - game ends
			return pos, 0, top, deck, 0

	# NOW reveal the base card S
	S = base[pos]

	# Determine if guess was correct (compare S vs G)
	is_correct = compare_cards(S, G, guess)

	# Remove the base card (it is no longer used)
	# (In this implementation, we just don't reference it again)

	# Place G as the new top card at this position
	top[pos] = G

	# Update position based on result
	if is_correct:
		new_pos = pos + 1
		restarts = 0
	else:
		new_pos = 0  # Restart
		restarts = 1

	if verbose:
		pos_name = chr(65 + pos)  # A, B, C, D, E
		result = "✓ CORRECT" if is_correct else "✗ WRONG"
		print(f"    Blind Guess at {pos_name}: Guess={guess:6} (blind!) | Base={S} Drew={G} | {result}")
		if not is_correct:
			print(f"    ⟲ Restarting from position A")

	return new_pos, 1, top, deck, restarts

def reference_guess_step(deck, top, pos, count_cards=False, verbose=False):
	"""
	Reference Guess Step: Called when top[pos] exists (subsequent attempt at this position).

	Compare top[pos] to deck average, make guess, draw card, compare.
	The top card is ALWAYS replaced with the newly drawn card.

	Returns: (new_pos, guess_count, top_updated, deck_updated, restarts)
	- new_pos: pos+1 if correct (advance), 0 if wrong (restart)
	- guess_count: 1
	- top_updated: list with top[pos] replaced by the drawn card
	- deck_updated: potentially refilled deck if it ran out
	- restarts: 1 if wrong, 0 if correct
	"""
	# Reference card R = top[pos]
	R = top[pos]

	# Choose guess based on counting mode or simple heuristic
	if count_cards:
		higher_count = sum(1 for c in deck if c > R)
		lower_count = sum(1 for c in deck if c < R)
		if higher_count > lower_count:
			guess = "higher"
		elif lower_count > higher_count:
			guess = "lower"
		else:
			guess = random.choice(["higher", "lower"])
	else:
		# non-counting: use static average rank heuristic (average of entire deck)
		AVG_RANK = sum(RANKS) / len(RANKS)
		if R > AVG_RANK:
			guess = "lower"
		elif R < AVG_RANK:
			guess = "higher"
		else:
			guess = random.choice(["higher", "lower"])

	# Draw the new card Y
	Y = draw_card(deck)
	if Y is None:
		# Deck empty - refill it
		deck = refill_deck(top)
		Y = draw_card(deck)
		if Y is None:
			# Still empty after refill - game ends
			return pos, 0, top, deck, 0

	# Determine if guess was correct
	is_correct = compare_cards(R, Y, guess)

	# ALWAYS replace the top card with the newly drawn card
	top[pos] = Y

	if is_correct:
		# Advance to next position
		new_pos = pos + 1
		restarts = 0
	else:
		# Restart from position 0
		new_pos = 0
		restarts = 1

	if verbose:
		pos_name = chr(65 + pos)  # A, B, C, D, E
		result = "✓ CORRECT" if is_correct else "✗ WRONG"
		print(f"    Reference Guess at {pos_name}: Ref={R} | Guess={guess:6} | Drew={Y} | {result}")
		print(f"    → Top[{pos_name}] updated: {R} → {Y}")
		if not is_correct:
			print(f"    ⟲ Restarting from position A")

	return new_pos, 1, top, deck, restarts

def run_single_game(args):
	"""Wrapper for multiprocessing. args -> (index, count_cards)"""
	_, count_cards = args
	guesses, restarts = play_one_game(count_cards=count_cards, verbose=False)
	return guesses, restarts

def play_one_game(count_cards=False, verbose=False):
	"""
	Play one complete game of Bus Driver according to the specification.

	Returns: (guesses, restarts) - number of guesses and restart count
	"""
	# 1. Setup
	deck = new_deck()
	base = [draw_card(deck) for _ in range(5)]  # Deal 5 base cards
	top = [None] * 5  # Top card slots (initially empty)
	pos = 0  # Current position (0-4)
	guesses = 0
	restarts = 0
	max_guesses = 10000  # Safety limit to prevent infinite loops

	if verbose:
		print(f"Starting game. Base cards: {base}")
		print(f"Deck has {len(deck)} cards remaining.\n")

	# 2. Gameplay Loop - repeat until player clears all five positions
	while pos < 5 and guesses < max_guesses:
		if verbose:
			pos_letter = chr(65 + pos)  # A, B, C, D, E
			print(f"Step {guesses + 1}: Position {pos_letter}, top={top}")

		# Determine which step to execute
		if top[pos] is not None:
			# Reference Guess Step (when top[pos] exists - subsequent attempt)
			if verbose:
				pos_letter = chr(65 + pos)
				print(f"  → Reference guess step at {pos_letter} (using top={top[pos]} as reference)")
			pos, g, top, deck, r = reference_guess_step(deck, top, pos, count_cards=count_cards, verbose=verbose)
		else:
			# Blind Guess Step (when top[pos] is empty - first attempt at this position)
			if verbose:
				pos_letter = chr(65 + pos)
				print(f"  → Blind guess at position {pos_letter} (vs base {base[pos]})")
			pos, g, top, deck, r = blind_guess_step(deck, base, top, pos, count_cards=count_cards, verbose=verbose)

		# Update counters
		guesses += g
		restarts += r

		# Check if game ended (deck truly empty)
		if g == 0:
			if verbose:
				print("  ✗ Game ended (deck exhausted)!")
			break

		if verbose:
			if pos < 5:
				print(f"  → New pos: {chr(65 + pos)}, Guesses so far: {guesses}, Restarts: {restarts}\n")

	# 6. Winning Condition - player wins when pos == 5
	if pos == 5:
		result = "✓ WON"
	elif guesses >= max_guesses:
		result = "✗ LOST (max guesses reached)"
	else:
		result = "✗ LOST (deck exhausted)"

	if verbose:
		print(f"Game ended: {result}")
		print(f"Total guesses: {guesses}, Total restarts: {restarts}\n")

	return guesses, restarts

# Example: Play a single game with verbose output
if __name__ == "__main__":
	print("=" * 70)
	print(" " * 20 + "🚌 BUS DRIVER CARD GAME 🚌")
	print("=" * 70)
	print()

	# Toggle counting mode here: True = count cards, False = simple average heuristic
	COUNT_CARDS_MODE = False
	guesses, restarts = play_one_game(count_cards=COUNT_CARDS_MODE, verbose=True)

	print()
	print("=" * 70)
	print(f"{'Game Complete':^70}")
	print(f"{'Total Guesses: ' + str(guesses):^70}")
	print(f"{'Total Restarts: ' + str(restarts):^70}")
	print("=" * 70)

	# Run multiple games to get statistics
	print("\n📊 Running 100000 games for statistics...\n")

	# Use multiprocessing for faster execution
	num_processes = os.cpu_count()  # Use all available CPU cores
	num_games = 100000

	# Prepare args list: (index, count_cards)
	args = [(i, COUNT_CARDS_MODE) for i in range(num_games)]
	with Pool(num_processes) as pool:
		results = pool.map(run_single_game, args)

	# Unpack results
	guesses_list = [g for g, r in results]
	restarts_list = [r for g, r in results]

	avg_guesses = sum(guesses_list) / len(guesses_list)
	min_guesses = min(guesses_list)
	max_guesses = max(guesses_list)
	median_guesses = median(guesses_list)

	avg_restarts = sum(restarts_list) / len(restarts_list)
	min_restarts = min(restarts_list)
	max_restarts = max(restarts_list)
	median_restarts = median(restarts_list)

	print(f"{'Results Summary':^70}")
	print("-" * 70)
	print(f"  Average guesses per game:  {avg_guesses:>8.2f}")
	print(f"  Median guesses per game:   {median_guesses:>8.2f}")
	print(f"  Minimum guesses:           {min_guesses:>8}")
	print(f"  Maximum guesses:           {max_guesses:>8}")
	print()
	print(f"  Average restarts per game: {avg_restarts:>8.2f}")
	print(f"  Median restarts per game:  {median_restarts:>8.2f}")
	print(f"  Minimum restarts:          {min_restarts:>8}")
	print(f"  Maximum restarts:          {max_restarts:>8}")
	print(f"  Used {num_processes} CPU cores")
	print("-" * 70)
	print()

	# Plot histograms (only if matplotlib is available)
	if HAS_MATPLOTLIB:
		try:
			fig, axes = plt.subplots(1, 1, figsize=(15, 6))

			# Guesses histogram
			# axes[0].hist(guesses_list, bins=50, edgecolor='black', alpha=0.7, color='steelblue')
			# axes[0].axvline(avg_guesses, color='red', linestyle='--', linewidth=2, label=f'Average: {avg_guesses:.2f}')
			# axes[0].set_xlabel('Number of Guesses', fontsize=12, fontweight='bold')
			# axes[0].set_ylabel('Frequency', fontsize=12, fontweight='bold')
			# axes[0].set_title('Distribution of Guesses to Win (100000 games)', fontsize=13, fontweight='bold')
			# axes[0].legend(fontsize=11)
			# axes[0].grid(True, alpha=0.3)

			# Restarts histogram
			axes.hist(restarts_list, bins=50, edgecolor='black', alpha=0.7, color='coral')
			axes.axvline(avg_restarts, color='darkred', linestyle='--', linewidth=2, label=f'Average: {avg_restarts:.2f}')
			axes.set_xlabel('Number of Restarts', fontsize=12, fontweight='bold')
			axes.set_ylabel('Frequency', fontsize=12, fontweight='bold')
			axes.set_title('Distribution of Restarts to Win (100000 games)', fontsize=13, fontweight='bold')
			axes.legend(fontsize=11)
			axes.grid(True, alpha=0.3)

			plt.tight_layout()
			plt.show()
		except Exception as e:
			print(f"(Error creating visualization: {e})")
	else:
		print("(Matplotlib not available - skipping visualization)")
