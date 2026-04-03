# 🌍 Global Temperature Trends — Exploratory Data Analysis

An exploratory data analysis (EDA) project examining global surface temperature anomalies from 1880 to 2024, using the NASA GISTEMP dataset.

## Overview

This project demonstrates core data science skills applied to a real-world, publicly available dataset:

- **Data wrangling** with pandas (handling missing values, reshaping, aggregation)
- **Exploratory analysis** to identify trends, seasonal patterns, and distributional shifts
- **Statistical testing** to validate observed differences (t-test, linear regression)
- **Data visualisation** with matplotlib and seaborn

The project is intentionally kept clean and focused — prioritising clarity and reproducibility over complexity.

"I chose this dataset because I wanted to practise time series visualisation on real-world data with a clear narrative. Climate data is ideal — it's clean, well-documented, and the story it tells is unambiguous."

---

## Key Questions

1. How have global average temperatures changed since 1880?
2. Is warming accelerating in recent decades?
3. Which months show the strongest warming signal?
4. How do pre- and post-1980 temperature distributions compare?

---

## Dataset

**Source:** [NASA GISS Surface Temperature Analysis (GISTEMP v4)](https://data.giss.nasa.gov/gistemp/)

- Global surface temperature anomalies relative to the **1951–1980 average baseline**
- Monthly, seasonal, and annual means from **1880 to present**
- Freely available, widely used in climate research

---

## Visualisations

### 1. Long-Term Global Trend
Annual temperature anomalies (1880–2024) with 10-year rolling mean and linear trend line.

![Global Trend](plots/01_global_temp_trend.png)

### 2. Decade-by-Decade Mean Anomaly
Comparing average anomalies per decade to show acceleration over time.

![Decade Comparison](plots/02_decade_comparison.png)

### 3. Seasonal Patterns
Which months have the highest mean anomaly, and which are warming fastest?

![Seasonal Patterns](plots/03_seasonal_patterns.png)

### 4. Pre vs Post-1980 Distribution
Distribution shift and box plot comparison between the two climate periods.

![Pre vs Post 1980](plots/04_pre_post_1980.png)

### 5. Monthly Heatmap (1945–2024)
Year-by-month heatmap making the transition to a warmer regime visually clear.

![Monthly Heatmap](plots/05_monthly_heatmap.png)

---

## Key Findings

| Finding | Value |
|---|---|
| Overall warming trend | ~+0.19°C per decade |
| Mean anomaly 1880–1979 | ~−0.05°C |
| Mean anomaly 1980–2024 | ~+0.65°C |
| Shift in means | ~+0.70°C |
| Statistical significance | p < 0.001 (t-test) |

- The upward trend is statistically significant across the full record.
- Warming has accelerated noticeably post-1980, with consistently positive anomalies.
- Winter months (Dec–Feb) show some of the highest warming rates per decade.
- The monthly heatmap clearly shows the shift from a cooler to a warmer climate regime around the early 1980s.

---

## How to Run

### 1. Clone the repo
```bash
git clone https://github.com/SuditiSharma/global-temperature-analysis.git
cd global-temperature-analysis
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the dataset
```bash
python download_data.py
```
This fetches the latest GISTEMP data directly from NASA and saves it to `/data/global_temp.csv`.

> Alternatively, download manually from [NASA GISTEMP](https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv) and place in the `/data` folder.

### 4. Open the notebook
```bash
jupyter notebook climate_analysis.ipynb
```

Run all cells in order. Plots are saved to the `/plots` folder.

---

## Project Structure

```
global-temperature-analysis/
│
├── climate_analysis.ipynb   # Main analysis notebook
├── download_data.py         # Script to fetch NASA dataset
├── requirements.txt         # Python dependencies
├── data/
│   └── global_temp.csv      # NASA GISTEMP dataset (downloaded via script)
└── plots/
    ├── 01_global_temp_trend.png
    ├── 02_decade_comparison.png
    ├── 03_seasonal_patterns.png
    ├── 04_pre_post_1980.png
    └── 05_monthly_heatmap.png
```

---

## Tools & Libraries

| Library | Use |
|---|---|
| `pandas` | Data loading, cleaning, manipulation |
| `numpy` | Numerical operations, rolling windows |
| `matplotlib` | Core plotting |
| `seaborn` | Statistical visualisations, heatmap |
| `scipy.stats` | Linear regression, t-test |

---

## Author

**Suditi Sharma**  
MSc Computer Science with Data Science — University of Strathclyde  
[LinkedIn](https://www.linkedin.com/in/suditi-sharma) | [GitHub](https://github.com/SuditiSharma)

---

## Potential Extensions

- Regional breakdown using [Berkeley Earth](http://berkeleyearth.org/data/) dataset
- Correlation with atmospheric CO₂ data (Mauna Loa Observatory)
- Time series forecasting with ARIMA or Prophet
- Interactive dashboard using Plotly or Streamlit
