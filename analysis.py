"""
India Agriculture Crop Production Analysis
IIT Guwahati | AI & ML Program | Module 1 Project
Author: Prannti Agnihotri
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── 1. Load Data ──────────────────────────────────────────────────────────────
# Dataset: https://www.kaggle.com/datasets/pyatakov/india-agriculture-crop-production
df = pd.read_csv('india_crop_production.csv')
print("Shape:", df.shape)
print(df.head())

# ── 2. Data Cleaning ──────────────────────────────────────────────────────────
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Standardize production units to Tonnes
def unit_standardization(row):
    if row['Production Units'] == 'Nuts':
        return np.round(row['Production'] / 500, 0)
    elif row['Production Units'] == 'Tonnes':
        return row['Production']
    else:
        return np.round(row['Production'] / 4.59296, 0)

df['Production_Tonnes'] = df.apply(unit_standardization, axis=1)
df.drop(columns=['Production', 'Production Units', 'Area Units'], inplace=True)
df.dropna(subset=['Production_Tonnes'], inplace=True)

# ── 3. Exploratory Data Analysis ──────────────────────────────────────────────
print("\n--- Top 10 Crops by Frequency ---")
print(df['Crop'].value_counts().head(10))

print("\n--- Top 5 Producing States ---")
state_prod = df.groupby('State')['Production_Tonnes'].sum().sort_values(ascending=False)
print(state_prod.head(5))

print("\n--- Year-wise Production Trend ---")
year_prod = df.groupby('Crop_Year')['Production_Tonnes'].sum()
print(year_prod.tail(10))

# ── 4. Visualizations ─────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('India Agriculture Crop Production Analysis', fontsize=16, fontweight='bold')

# Plot 1: Top 10 crops by total production
top_crops = df.groupby('Crop')['Production_Tonnes'].sum().sort_values(ascending=False).head(10)
axes[0, 0].barh(top_crops.index, top_crops.values / 1e6, color=sns.color_palette("viridis", 10))
axes[0, 0].set_title('Top 10 Crops by Total Production (Million Tonnes)')
axes[0, 0].set_xlabel('Production (Million Tonnes)')

# Plot 2: Top 10 states by production
top_states = df.groupby('State')['Production_Tonnes'].sum().sort_values(ascending=False).head(10)
axes[0, 1].bar(top_states.index, top_states.values / 1e6, color=sns.color_palette("magma", 10))
axes[0, 1].set_title('Top 10 States by Total Production (Million Tonnes)')
axes[0, 1].set_xlabel('State')
axes[0, 1].set_ylabel('Production (Million Tonnes)')
axes[0, 1].tick_params(axis='x', rotation=45)

# Plot 3: Year-wise production trend
year_prod = df.groupby('Crop_Year')['Production_Tonnes'].sum()
axes[1, 0].plot(year_prod.index, year_prod.values / 1e6, marker='o', color='teal', linewidth=2)
axes[1, 0].set_title('Year-wise Total Production Trend')
axes[1, 0].set_xlabel('Year')
axes[1, 0].set_ylabel('Production (Million Tonnes)')
axes[1, 0].grid(True, alpha=0.3)

# Plot 4: Season-wise distribution
season_prod = df.groupby('Season')['Production_Tonnes'].sum().sort_values(ascending=False)
axes[1, 1].pie(season_prod.values, labels=season_prod.index, autopct='%1.1f%%',
               colors=sns.color_palette("Set2", len(season_prod)))
axes[1, 1].set_title('Production Distribution by Season')

plt.tight_layout()
plt.savefig('crop_production_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("\nPlot saved as crop_production_analysis.png")

# ── 5. Key Insights ───────────────────────────────────────────────────────────
print("\n" + "="*50)
print("KEY INSIGHTS")
print("="*50)
print(f"1. Total unique crops analyzed: {df['Crop'].nunique()}")
print(f"2. States covered: {df['State'].nunique()}")
print(f"3. Year range: {df['Crop_Year'].min()} - {df['Crop_Year'].max()}")
print(f"4. Top producing state: {state_prod.index[0]} ({state_prod.iloc[0]/1e6:.1f}M tonnes)")
print(f"5. Most cultivated crop: {df['Crop'].value_counts().index[0]}")
