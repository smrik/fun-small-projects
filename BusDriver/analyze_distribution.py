"""
Analyze the distribution of guess counts in Bus Driver game.
Investigate why certain guess counts (like 11) are rare or impossible.
"""
import random
from collections import defaultdict, Counter
from busdriver import play_one_game, new_deck, draw_card, compare_cards, RANKS

def play_game_with_trace(count_cards=False):
	"""
	Play one game and return detailed trace of what happened.
	Returns: (total_guesses, restarts, trace_events)
	"""
	# Setup
	deck = new_deck()
	base = [draw_card(deck) for _ in range(5)]
	top = [None] * 5
	pos = 0
	guesses = 0
	restarts = 0
	trace = []

	AVG_RANK = sum(RANKS) / len(RANKS)

	while pos < 5 and guesses < 10000:
		start_pos = pos
		is_blind = top[pos] is None

		if is_blind:
			# Blind guess
			S = base[pos]
			if count_cards:
				higher_count = sum(1 for c in deck if c > S)
				lower_count = sum(1 for c in deck if c < S)
				if higher_count > lower_count:
					guess = "higher"
				elif lower_count > higher_count:
					guess = "lower"
				else:
					guess = random.choice(["higher", "lower"])
			else:
				if S > AVG_RANK:
					guess = "lower"
				elif S < AVG_RANK:
					guess = "higher"
				else:
					guess = random.choice(["higher", "lower"])

			G = draw_card(deck)
			if G is None:
				break

			is_correct = compare_cards(S, G, guess)
			top[pos] = G

			if is_correct:
				pos += 1
			else:
				pos = 0
				restarts += 1

			trace.append({
				'guess_num': guesses + 1,
				'type': 'blind',
				'position': chr(65 + start_pos),
				'reference': S,
				'drew': G,
				'correct': is_correct,
				'new_pos': chr(65 + pos) if pos < 5 else 'WIN'
			})
		else:
			# Reference guess
			R = top[pos]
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
				if R > AVG_RANK:
					guess = "lower"
				elif R < AVG_RANK:
					guess = "higher"
				else:
					guess = random.choice(["higher", "lower"])

			Y = draw_card(deck)
			if Y is None:
				break

			is_correct = compare_cards(R, Y, guess)
			top[pos] = Y

			if is_correct:
				pos += 1
			else:
				pos = 0
				restarts += 1

			trace.append({
				'guess_num': guesses + 1,
				'type': 'reference',
				'position': chr(65 + start_pos),
				'reference': R,
				'drew': Y,
				'correct': is_correct,
				'new_pos': chr(65 + pos) if pos < 5 else 'WIN'
			})

		guesses += 1

	return guesses, restarts, trace

def analyze_theoretical_possibilities():
	"""
	Mathematically analyze which guess counts are possible.
	"""
	print("=" * 80)
	print("THEORETICAL ANALYSIS: Possible Guess Counts")
	print("=" * 80)
	print()

	print("Game structure:")
	print("- 5 positions (A, B, C, D, E)")
	print("- Each position needs 1 guess minimum")
	print("- When you fail at position X, you restart to position A")
	print("- After first visit, all positions use reference guessing")
	print()

	# Minimum is 5 (all correct first time)
	print("Minimum guesses: 5 (no failures)")
	print()

	# Let's enumerate small cases
	print("Enumerating possible paths for small guess counts:")
	print()

	# 5 guesses: A B C D E (all correct) ✓
	print("5 guesses:")
	print("  - A✓ B✓ C✓ D✓ E✓")
	print()

	# 6 guesses: fail once, restart, succeed
	print("6 guesses:")
	print("  - A✗ A✓ B✓ C✓ D✓ E✓  (fail at A)")
	print()

	# 7 guesses
	print("7 guesses:")
	print("  - A✓ B✗ A✓ B✓ C✓ D✓ E✓  (fail at B)")
	print("  - A✗ A✗ A✓ B✓ C✓ D✓ E✓  (fail twice at A)")
	print()

	# 8 guesses
	print("8 guesses:")
	print("  - A✓ B✓ C✗ A✓ B✓ C✓ D✓ E✓  (fail at C)")
	print("  - A✗ A✓ B✗ A✓ B✓ C✓ D✓ E✓  (fail at A, then at B)")
	print("  - A✓ B✗ A✗ A✓ B✓ C✓ D✓ E✓  (fail at B, then at A)")
	print("  - A✗ A✗ A✗ A✓ B✓ C✓ D✓ E✓  (fail 3x at A)")
	print()

	# 9 guesses
	print("9 guesses:")
	print("  - A✓ B✓ C✓ D✗ A✓ B✓ C✓ D✓ E✓  (fail at D)")
	print("  - A✓ B✗ A✓ B✗ A✓ B✓ C✓ D✓ E✓  (fail at B twice)")
	print("  - ... (many other combinations)")
	print()

	# 10 guesses
	print("10 guesses:")
	print("  - A✓ B✓ C✓ D✓ E✗ A✓ B✓ C✓ D✓ E✓  (fail at E)")
	print("  - ... (many other combinations)")
	print()

	# 11 guesses - THIS IS THE INTERESTING ONE
	print("11 guesses - WHY IS THIS RARE?")
	print("  Let's think about this systematically...")
	print()
	print("  To get 11 total guesses, we need:")
	print("  - 5 guesses to win in the final run")
	print("  - 6 guesses spent on failures")
	print()
	print("  Ways to spend 6 guesses on failures:")
	print("  - Fail at E once: costs 5 guesses to get there + 1 fail = 6 ✓")
	print("    Path: A✓ B✓ C✓ D✓ E✗ A✓ B✓ C✓ D✓ E✓ = 10 guesses")
	print("    Wait, that's only 10!")
	print()
	print("  - Fail at D once, then somewhere else:")
	print("    To reach D: 4 guesses")
	print("    Fail at D: +1 guess")
	print("    Remaining failures: 1 guess")
	print("    This means 1 more failure after restarting")
	print()
	print("    After failing at D (4+1=5 guesses spent):")
	print("    - Restart to A, then fail at A: 5+1 = 6 guesses (need 5 more to win = 11 total) ✓")
	print("      Path: A✓ B✓ C✓ D✗ A✗ A✓ B✓ C✓ D✓ E✓ = 11 guesses!")
	print()
	print("  So 11 IS possible! Let's check why it might be rare...")
	print()

	# 12 guesses
	print("12 guesses - WHY IS THIS COMMON?")
	print("  Ways to get 12:")
	print("  - Fail at E, then at A: A✓ B✓ C✓ D✓ E✗ A✗ A✓ B✓ C✓ D✓ E✓ = 12 ✓")
	print("  - Fail at D twice: A✓ B✓ C✓ D✗ A✓ B✓ C✓ D✗ A✓ B✓ C✓ D✓ E✓ = 13")
	print("    That's 13, not 12")
	print("  - Fail at D, then fail at B: A✓ B✓ C✓ D✗ A✓ B✗ A✓ B✓ C✓ D✓ E✓ = 12 ✓")
	print("  - Fail at C, then fail at B: A✓ B✓ C✗ A✓ B✗ A✓ B✓ C✓ D✓ E✓ = 11")
	print("    That's 11, not 12!")
	print()
	print("  There seem to be MANY ways to get 12 guesses!")
	print()

def collect_sample_traces():
	"""
	Collect traces from games with specific guess counts.
	"""
	print("=" * 80)
	print("EMPIRICAL ANALYSIS: Collecting Sample Game Traces")
	print("=" * 80)
	print()

	# Collect games by guess count
	games_by_count = defaultdict(list)
	target_counts = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
	samples_needed = 5

	print(f"Collecting {samples_needed} samples for each guess count {target_counts}...")

	attempts = 0
	max_attempts = 1000000

	while attempts < max_attempts and any(len(games_by_count[c]) < samples_needed for c in target_counts):
		guesses, restarts, trace = play_game_with_trace(count_cards=False)

		if guesses in target_counts and len(games_by_count[guesses]) < samples_needed:
			games_by_count[guesses].append((guesses, restarts, trace))

		attempts += 1

		if attempts % 10000 == 0:
			counts_found = {c: len(games_by_count[c]) for c in target_counts}
			print(f"  Attempt {attempts}: {counts_found}")

	print()
	print(f"Completed after {attempts} attempts")
	print()

	# Show counts found
	print("Samples collected:")
	for count in sorted(target_counts):
		print(f"  {count:2d} guesses: {len(games_by_count[count]):2d} samples")
	print()

	# Show example traces
	print("=" * 80)
	print("EXAMPLE GAME TRACES")
	print("=" * 80)
	print()

	for count in sorted(target_counts):
		if games_by_count[count]:
			print(f"\n{'=' * 80}")
			print(f"Example game with {count} guesses:")
			print('=' * 80)
			guesses, restarts, trace = games_by_count[count][0]
			print(f"Total guesses: {guesses}, Restarts: {restarts}")
			print()

			# Create a compact path representation
			path = []
			for event in trace:
				symbol = '✓' if event['correct'] else '✗'
				path.append(f"{event['position']}{symbol}")

			print(f"Path: {' '.join(path)}")
			print()

			# Detailed trace
			print("Detailed trace:")
			for event in trace:
				guess_type = "BLIND" if event['type'] == 'blind' else "REF  "
				symbol = '✓' if event['correct'] else '✗'
				print(f"  #{event['guess_num']:2d} [{guess_type}] {event['position']}: "
				      f"ref={event['reference']:2d} drew={event['drew']:2d} {symbol} → {event['new_pos']}")

	return games_by_count

def analyze_distribution():
	"""
	Run many games and analyze the distribution statistically.
	"""
	print("\n" + "=" * 80)
	print("STATISTICAL ANALYSIS: Running 100,000 games")
	print("=" * 80)
	print()

	num_games = 100000
	guess_counts = []

	print(f"Running {num_games} games...")
	for i in range(num_games):
		if i > 0 and i % 10000 == 0:
			print(f"  {i:6d} games completed...")
		guesses, restarts = play_one_game(count_cards=False, verbose=False)
		guess_counts.append(guesses)

	print(f"  {num_games:6d} games completed!")
	print()

	# Count frequency of each guess count
	counter = Counter(guess_counts)

	print("Distribution of guess counts:")
	print("-" * 80)
	print(f"{'Guesses':<10} {'Frequency':<12} {'Percentage':<12} {'Visual'}")
	print("-" * 80)

	for count in sorted(counter.keys()):
		if count <= 30:  # Only show up to 30 for readability
			freq = counter[count]
			pct = (freq / num_games) * 100
			bar_length = int(pct * 2)  # Scale for display
			bar = '█' * bar_length
			print(f"{count:<10} {freq:<12} {pct:>6.3f}%      {bar}")

	print("-" * 80)
	print()

	# Highlight the interesting cases
	print("Key observations:")
	print(f"  10 guesses: {counter[10]:6d} occurrences ({counter[10]/num_games*100:.3f}%)")
	print(f"  11 guesses: {counter[11]:6d} occurrences ({counter[11]/num_games*100:.3f}%)")
	print(f"  12 guesses: {counter[12]:6d} occurrences ({counter[12]/num_games*100:.3f}%)")
	print()
	print(f"  Ratio of 12 to 11: {counter[12] / max(counter[11], 1):.2f}x")
	print()

if __name__ == "__main__":
	# Part 1: Theoretical analysis
	analyze_theoretical_possibilities()

	print("\n\n")

	# Part 2: Empirical analysis with traces
	games_by_count = collect_sample_traces()

	print("\n\n")

	# Part 3: Statistical distribution
	analyze_distribution()

	print("\n" + "=" * 80)
	print("ANALYSIS COMPLETE")
	print("=" * 80)
