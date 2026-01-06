# 1. Install (if needed) and load packages
if (!requireNamespace("sf", quietly=TRUE))        install.packages("sf")
if (!requireNamespace("rnaturalearth", quietly=TRUE)) install.packages("rnaturalearth")
if (!requireNamespace("rnaturalearthdata", quietly=TRUE)) install.packages("rnaturalearthdata")
if (!requireNamespace("ggplot2", quietly=TRUE))   install.packages("ggplot2")
if (!requireNamespace("dplyr", quietly=TRUE))     install.packages("dplyr")
if (!requireNamespace("readr", quietly=TRUE))     install.packages("readr")
library(sf)
library(rnaturalearth)
library(rnaturalearthdata)
library(ggplot2)
library(dplyr)
library(readr)

# 2. Read & clean your table (inline for convenience)
#    Assume you already have `test` in your workspace
raw <- read_delim("test.csv", delim = ";", 
                  escape_double = FALSE,
                  col_types = cols(
                    `Avg MC` = col_number(),
                    `Avg Lev` = col_number(), `Sum Lev` = col_number(), 
                    `WA Lev` = col_number()), locale = locale(decimal_mark = ",", 
                                                              grouping_mark = "."),
                  trim_ws = TRUE)

# 3. Clean & transform
df <- raw %>%
  # drop the totals row
  filter(Countries != "Grand_Total") %>%
  # fix numeric columns: remove thousands sep (.), swap decimal mark to . then as.numeric()
  mutate(
    # rename Turkey for Natural Earth
    country  = recode(Countries,
                      "Türkiye" = "Turkey",
                      "United_Kingdom" = "United Kingdom",
                      .default = Countries)
  )

# 4. Get Europe map
europe_sf <- ne_countries(scale = "medium",
                          continent = "Europe",
                          returnclass = "sf")

# 5. Join your data to the map
map_data <- europe_sf %>%
  left_join(df, by = c("name" = "country"))

# 6. Plot: choropleth of Sum_Lev using ggplot2
ggplot(map_data) +
  geom_sf(aes(fill = `Sum Lev`), color = "white", size = 0.3) +
  scale_fill_viridis_c(option = "plasma", na.value = "grey90", name = "Sum Lev") +
  coord_sf(xlim = c(-25, 40), ylim = c(34, 72), expand = FALSE) +
  theme_void() +
  labs(
    title = "Sum of Leverage by Country in Europe",
    x = "Longitude",
    y = "Latitude"
  )
