#  India Agriculture Crop Production Analysis

> **IIT Guwahati | AI & ML Program | Module 1 Project**

## Overview
End-to-end exploratory data analysis of India's agricultural crop production across states, seasons, and years. Identifies top-producing states, highest-yield crops, and historical production trends using Python data science libraries.

##  Problem Statement
India's agricultural data is multi-dimensional — different crops, units (Tonnes, Nuts, Bales), seasons, and states. The goal is to **standardize, clean, and extract actionable insights** from this dataset to understand production patterns.

##  Tech Stack
| Tool | Purpose |
|------|---------|
| Python | Core language |
| Pandas | Data manipulation, groupby, cleaning |
| NumPy | Numerical operations, unit conversion |
| Matplotlib | Static visualizations |
| Seaborn | Statistical plots |

##  Key Findings
- **Top producing state**: Uttar Pradesh (Rice, Wheat dominant)
- **Most cultivated crop**: Rice — grown across 25+ states
- **Production trend**: Steady growth from 1997–2015, Kharif season dominates
- **Unit challenge solved**: Converted Nuts → Tonnes (÷500), Bales → Tonnes (÷4.59) for consistent analysis

##  Project Structure
```
01_india_agriculture/
├── analysis.py          # Main EDA script
├── india_crop_production.csv   # Dataset (from Kaggle)
├── crop_production_analysis.png  # Output visualizations
└── README.md
```

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python analysis.py
```


## Dataset
[India Agriculture Crop Production — Kaggle](https://www.kaggle.com/datasets/pyatakov/india-agriculture-crop-production)
