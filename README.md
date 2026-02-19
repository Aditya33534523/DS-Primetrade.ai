# Trader Performance vs Market Sentiment
### Data Science Intern Assignment — Primetrade.ai

> Analyzing how Bitcoin Fear/Greed sentiment relates to trader behavior and performance on Hyperliquid.

---

##  Repository Structure

```
├── notebook.ipynb          # Main analysis notebook
├── app.py                  # Streamlit dashboard (bonus)
├── README.md               # This file
└── data/
    └── (datasets downloaded via links below)
```

---

## Setup & How to Run

### Option A — Google Colab (Recommended)
1. Open `notebook.ipynb` in [Google Colab](https://colab.research.google.com/drive/1nmLQxlJkA5iDYd4z4Abnh62ml4GtD6an?authuser=1#scrollTo=wUWs7C-rgbV1)
2. Download dataset from https://drive.google.com/file/d/1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf/view?usp=sharing and https://drive.google.com/file/d/1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs/view?usp=sharing
3. Run all cells top to bottom (`Runtime → Run All`).

### Option B — Local Setup
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/trader-sentiment-analysis.git
cd trader-sentiment-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn scikit-learn ydata-profiling streamlit

# 3. Run the notebook
jupyter notebook Data_Analysis_Assignment_Aditya_Bhuva.ipynb

# 4. (Optional) Run Streamlit dashboard
streamlit run bonus.py
```

### Datasets
| Dataset | Link |
|---------|------|
| Bitcoin Fear/Greed Sentiment | [Download](https://drive.google.com/file/d/1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf/view) |
| Hyperliquid Trader Data | [Download](https://drive.google.com/file/d/1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs/view) |

Place both downloaded CSV files in the `data/` folder before running.

---

## Methodology

### 1. Data Preparation
- Loaded both datasets and documented shape, missing values, and duplicates
- Converted timestamps to datetime and aligned both datasets on a **daily date key**
- Merged trader data with sentiment classification (Fear / Greed) by date
- Simplified 5-class sentiment (Extreme Fear → Fear, Extreme Greed → Greed) for cleaner analysis
- Computed daily metrics per trader: total PnL, win rate, trade count, avg position size, long/short ratio

### 2. Analysis
- Compared PnL, win rate, and trade frequency across sentiment categories
- Used boxplots to detect behavioral shifts (leverage, size, bias) on Fear vs Greed days
- Segmented traders by position size, trade frequency, and overall profitability
- Built a Random Forest classifier to predict next-day profitability
- Applied KMeans clustering + PCA to identify behavioral archetypes

---

## Key Insights

### Insight 1 — Greed Days Drive Higher Win Rates
Traders achieved a meaningfully higher average win rate on Greed and Extreme Greed days compared to Fear days. This suggests market momentum during Greed periods creates more favorable conditions for profitable trades.

### Insight 2 — Traders Don't Reduce Risk on Fear Days
Despite negative sentiment, traders maintained similar or larger position sizes on Fear days. This overconfidence led to higher losses — traders who reduced size on Fear days outperformed those who didn't.

### Insight 3 — Frequent Traders Outperform on Greed Days
High-frequency traders showed significantly better PnL on Greed days compared to infrequent traders. However, on Fear days, frequent trading actually increased losses — suggesting sentiment should gate trade frequency decisions.

---

## Strategy Recommendations

### Strategy 1 — Sentiment-Gated Position Sizing
| Sentiment | Action |
|-----------|--------|
| Extreme Fear | Reduce position size by 50%, avoid new longs |
| Fear | Reduce position size by 30%, stay selective |
| Neutral | Trade normally |
| Greed | Normal to slightly larger positions, long bias |
| Extreme Greed | Watch for reversal, don't over-extend |

> **Rule of thumb:** *"On Fear days, protect capital first. On Greed days, ride momentum — but exit before the crowd."*

### Strategy 2 — Frequency Adjustment by Sentiment
- **Frequent traders** should increase activity on Greed days (higher hit rate)
- **Infrequent traders** should stay out on Fear days entirely
- Both segments benefit from reducing trade count during Extreme Fear

> **Rule of thumb:** *"Let sentiment decide when to trade, let your strategy decide what to trade."*

---

## Bonus Features

### Predictive Model
- **Target:** Will a trader be profitable tomorrow? (binary classification)
- **Features:** Sentiment score, trade count, win rate, long/short ratio, position size, fees
- **Model:** Random Forest Classifier
- **Key finding:** Today's win rate and sentiment encoding were the strongest predictors of next-day profitability

### Trader Clustering (Behavioral Archetypes)
Using KMeans (K=3) on scaled trader-level features:
| Cluster | Archetype | Characteristics |
|---------|-----------|-----------------|
| 0 | Risky Losers | High position size, low win rate, negative PnL |
| 1 | Consistent Winners | Moderate size, high win rate, positive PnL |
| 2 | Casual Traders | Low frequency, small size, mixed PnL |

### Streamlit Dashboard
Interactive dashboard with sentiment filter, KPI cards, PnL charts, and raw data explorer.
Run with: `streamlit run app.py`

---

## Dependencies
```
pandas
numpy
matplotlib
seaborn
scikit-learn
ydata-profiling
streamlit
jupyter
```

---

## Submission
**Name:** Bhuva Aditya 
**Email:** adityabhuva37@email.com  
**Submitted to:** chetan@primetrade.ai / sonika@primetrade.ai  
**Subject:** Junior Data Scientist – Trader Behavior Insights