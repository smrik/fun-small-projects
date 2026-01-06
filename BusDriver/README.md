# BusDriver - Card Game Probability Simulator

Monte Carlo simulation and statistical analysis of the drinking card game "Bus Driver".

## Overview

This project analyzes the probability distributions and statistical properties of the Bus Driver card game using Monte Carlo simulations. It investigates win rates, distribution characteristics, and potential biases in the game mechanics.

## The Game

Bus Driver is a drinking card game where players attempt to successfully navigate a pyramid of cards by guessing properties (red/black, higher/lower, inside/outside, suit). The simulation helps understand the mathematical probabilities behind the game.

## Features

- **Monte Carlo Simulation**: Runs thousands of game simulations to gather statistics
- **Distribution Analysis**: Analyzes win/loss distributions
- **Bias Investigation**: Checks for systematic biases in game outcomes
- **Visualization**: Optional matplotlib plots for distribution visualization
- **Kobo Integration**: Export results to Kobo e-reader format (kobocsv.py)

## Tech Stack

- **Python 3**
- **matplotlib**: For visualization (optional)
- **Standard library**: random, statistics

## Files

- `busdriver.py` - Main game simulation
- `analyze_distribution.py` - Statistical analysis of results
- `investigate_bias.py` - Bias detection and analysis
- `kobocsv.py` - Kobo e-reader export utility

## Usage

Run the main simulation:
```bash
python busdriver.py
```

Analyze results:
```bash
python analyze_distribution.py
```

Check for biases:
```bash
python investigate_bias.py
```

## Results

The simulation provides insights into:
- Probability of winning at each stage
- Expected number of attempts
- Distribution of game lengths
- Any systematic biases in card dealing

## Implementation Details

The simulator:
1. Deals a standard 52-card deck
2. Simulates player guesses (can be random or strategic)
3. Tracks successes/failures
4. Aggregates statistics over N runs
5. Analyzes resulting distributions

## Configuration

Modify simulation parameters in the main scripts:
- Number of simulations
- Guess strategy (random vs. optimal)
- Pyramid size
- Visualization options

## Status

**Complete** - Fully functional analysis tool

## Future Enhancements

- [ ] Add optimal strategy calculator
- [ ] Compare different guessing strategies
- [ ] Web interface for interactive simulation
- [ ] Export results to different formats

## License

MIT License

## Attribution

Organization and documentation created with assistance from Claude Code. All simulation code and analysis is original work.

---

*Statistical analysis project - 2025*
