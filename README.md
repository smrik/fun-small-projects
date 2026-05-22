# Fun Small Projects

A collection of small, experimental projects exploring various programming concepts and real-world problems.

## Projects

### 1. evas_flat - Holland2Stay Residence Monitor
**Web scraper and notification bot for tracking apartment availability**

A Python-based web scraper that monitors the Holland2Stay residential platform for new 1-bedroom apartments in Leiden. When new properties become available, it sends WhatsApp notifications via the CallMeBot API.

- **Tech Stack**: Python, Selenium, CallMeBot API
- **Features**: Automated monitoring, role-based notifications, caching
- **Status**: Functional prototype (75% complete)

[See evas_flat README](./evas_flat/README.md)

### 2. BusDriver - Card Game Probability Simulator
**Statistical analysis of the Bus Driver card game**

A Monte Carlo simulation analyzing the probability distributions and win rates for the drinking card game "Bus Driver". Includes distribution analysis and bias investigation.

- **Tech Stack**: Python, matplotlib
- **Features**: Monte Carlo simulation, statistical analysis, visualization
- **Status**: Complete analysis tool

[See BusDriver README](./BusDriver/README.md)

### 3. R-SP500-returns - S&P 500 Financial Analysis
**Advanced probability distribution fitting for market returns**

Financial analysis examining S&P 500 historical returns using Normal-Inverse Gaussian (NIG) distributions and MIDAS regression models for analyzing mixed-frequency financial data.

- **Tech Stack**: R, tidyverse, ggplot2, GeneralizedHyperbolic, midasr
- **Features**: NIG distribution fitting, MIDAS regression, geospatial visualization
- **Status**: Research/exploratory (50% complete)

[See R-SP500-returns README](./R-SP500-returns/README.md)

### 4. wc26-predictor - World Cup 2026 Office Prediction Pool
**Internal web app for a ~40-person office prediction pool**

A Next.js app implementing the full FootyMail WC 2026 internal pool design: match predictions with a modal UI, knockout bracket, live leaderboard ticker, mini-leagues, player history, scoring rules, and admin override panel.

- **Tech Stack**: Next.js 16, Tailwind CSS v4, TypeScript
- **Screens**: 8 screens (Predictions, Match modal, Bracket & bonuses, Leaderboard, My history, Mini-leagues, Rules, Admin)
- **Status**: Front-end implementation of the design handoff

[See wc26-predictor directory](./wc26-predictor/)

## Purpose

These projects represent explorations into different domains:
- **evas_flat**: Web scraping, automation, real-world API integration
- **BusDriver**: Probability theory, Monte Carlo methods, game theory
- **R-SP500-returns**: Financial econometrics, advanced statistics, time series
- **wc26-predictor**: UI implementation, Next.js App Router, design systems

## Installation & Usage

Each project has its own README with specific installation instructions and usage examples. Navigate to the individual project directories for details.

## License

MIT License - see individual project directories for details.

## Attribution

Project organization and documentation structure created with assistance from Claude Code. All code and analysis are original work.

---

*Collection of experimental projects - 2023-2024*
