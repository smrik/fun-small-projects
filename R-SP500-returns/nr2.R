library(tidyverse)
library(readr)
library(zoo)
library(xts)
require(doParallel)

num_cores <- parallel::detectCores() - 4
registerDoParallel(cores = num_cores)

# Load EPS data
eps_data <- read_csv("C:/Projects/Learning/Statsmodels/data/eps_data.csv")
eps_data$date <- as.Date(eps_data$date)
y <- zoo(eps_data$EPS, order.by = eps_data$date)
# y <- as.ts(y)
# y <- diff(log(y))

plot(y)

# Load monthly data
monthly_data <- read_csv("C:/Projects/Learning/Statsmodels/monthly_data.csv")
monthly_data$date <- as.Date(monthly_data$date)
vals <- monthly_data$Oil

x <- zoo(monthly_data$Oil, order.by = monthly_data$date)
# x <- ts(vals, start = c(2010, 7), frequency = 12)
# x <- diff(log(x))

# covner
first_x_yr  <- as.numeric(format(index(x)[1], "%Y"))
first_x_mon <- as.numeric(format(index(x)[1], "%m"))

x_ts <- ts(coredata(x),
           start     = c(first_x_yr, first_x_mon),
           frequency = 12)

#–– 3) Convert y (annual or quarterly) to ts ––
# If y is annual:
first_y_yr <- as.numeric(format(index(y)[1], "%Y"))
y_ts <- ts(coredata(y),
           start     = first_y_yr,
           frequency = 4)

y_ts <- diff(log(y_ts))
x_ts <- diff(log(x_ts))

y_fit <- window(y_ts, start = c(2011, 1))

# 3) Define a simple linear trend of the same length
trend <- seq_along(y_fit)

# 4) Fit the MIDAS model, letting midasr align x_ts automatically:
mr <- midas_r(
  y_fit ~ trend
  + fmls(x_ts, 2, 3, nealmon),
  start = list(x = rep(0, 3))
)

summary(mr)
