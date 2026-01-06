# R-SP500-returns - S&P 500 Financial Analysis

Advanced financial analysis examining S&P 500 historical returns using Normal-Inverse Gaussian (NIG) distributions and MIDAS regression models.

## Overview

This project explores the statistical properties of S&P 500 market returns by fitting advanced probability distributions and applying mixed-frequency data sampling (MIDAS) techniques. The analysis investigates whether heavy-tailed distributions like NIG better capture the characteristics of market returns compared to normal distributions.

## Features

- **NIG Distribution Fitting**: Fits Normal-Inverse Gaussian distributions to market return data
- **MIDAS Regression**: Analyzes relationships between different time-frequency data (e.g., daily returns vs. quarterly earnings)
- **Geospatial Visualization**: Creates choropleth maps of European financial leverage data
- **Time Series Analysis**: Historical S&P 500 data analysis (1928-present)

## Tech Stack

- **R language**
- **Core packages**: tidyverse, ggplot2, dplyr, readr
- **Financial packages**: GeneralizedHyperbolic, ghyp (NIG distributions), midasr
- **Geospatial**: sf, rnaturalearth, rnaturalearthdata
- **Time series**: zoo, xts
- **Parallel computing**: doParallel

## Files

- `NIG_distribution.Rmd` - Main R Markdown analysis notebook (202 lines)
- `NIG_distribution.nb.html` - Compiled HTML output with visualizations
- `nr1.R` - MIDAS regression template
- `nr2.R` - EPS/Oil price analysis using MIDAS
- `nr3.R` - European leverage choropleth map
- `S&P500.csv` - Historical S&P 500 price data (1928-present)
- `.RData` - R workspace
- `.Rhistory` - Command history

## Installation

```r
install.packages(c(
  "tidyverse", "ggplot2", "dplyr", "readr",
  "GeneralizedHyperbolic", "ghyp", "midasr",
  "sf", "rnaturalearth", "rnaturalearthdata",
  "zoo", "xts", "doParallel"
))
```

## Usage

Open the R Markdown notebook:
```r
# In RStudio
rmarkdown::render("NIG_distribution.Rmd")
```

Or run individual analysis scripts:
```r
source("nr1.R")  # MIDAS example
source("nr2.R")  # EPS/Oil analysis
source("nr3.R")  # European map
```

## Key Analyses

### 1. NIG Distribution Fitting
Fits Normal-Inverse Gaussian distribution to S&P 500 returns to capture:
- Fat tails (extreme events)
- Skewness (asymmetry)
- Excess kurtosis (peaked distribution)

### 2. MIDAS Regression
Examines relationships between:
- Daily stock returns and quarterly earnings
- Oil prices and EPS data
- Mixed-frequency macro indicators

### 3. Geospatial Analysis
Visualizes European financial leverage data on choropleth maps.

## Data Sources

- **S&P 500 data**: Historical price data from 1928
- **EPS data**: Cross-referenced from external sources (paths in code)
- **European data**: Geographic and financial data for EU countries

## Status

**50% Complete** - Exploratory/research code

Needs:
- [ ] Comprehensive README with methodology
- [ ] Clean up hardcoded file paths (use relative paths)
- [ ] Consolidate scripts into coherent workflow
- [ ] Add proper documentation for functions
- [ ] Include sample data or download instructions
- [ ] Consider R package structure

## Academic Context

This analysis explores concepts from:
- Financial econometrics
- Heavy-tailed distributions in finance
- Mixed-frequency data modeling
- Spatial finance

## Future Work

- [ ] Expand to other market indices
- [ ] Add more distribution comparisons (Student-t, stable distributions)
- [ ] Implement GARCH models
- [ ] Create Shiny dashboard for interactive exploration
- [ ] Publish as R package

## References

- Generalized Hyperbolic distributions (Barndorff-Nielsen, 1977)
- MIDAS regression (Ghysels et al., 2004)

## License

MIT License

## Attribution

Organization and documentation created with assistance from Claude Code. All analysis and R code is original work.

---

*Financial econometrics research - 2023-2024*
