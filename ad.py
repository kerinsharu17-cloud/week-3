import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# ==========================================
# STEP 1: Generate & Export Synthetic Dataset
# ==========================================
print("Generating logistics dataset...")
np.random.seed(42)  # For reproducible results
n_samples = 500

shipment_ids = [f"SHP-{1000 + i}" for i in range(n_samples)]
distance_km = np.random.uniform(50, 1200, n_samples).round(2)
shipment_weight_kg = np.random.uniform(10, 5000, n_samples).round(2)
carrier_type = np.random.choice(
    ["Air", "Rail", "Road", "Sea"], n_samples, p=[0.15, 0.25, 0.50, 0.10]
)

# Base delivery time (hours) with added noise
base_delivery_time = (distance_km / 60) + np.random.normal(2, 1.5, n_samples)
delivery_time_hours = np.maximum(1.0, base_delivery_time).round(2)

# Transport cost ($) based on mode, distance, and weight
carrier_multipliers = {"Air": 2.5, "Road": 1.2, "Rail": 0.8, "Sea": 0.5}
multipliers = np.array([carrier_multipliers[c] for c in carrier_type])
transport_cost_usd = (
    (distance_km * 0.5) + (shipment_weight_kg * 0.15)
) * multipliers + np.random.normal(20, 10, n_samples)
transport_cost_usd = np.maximum(50.0, transport_cost_usd).round(2)

# Delays in minutes (right-skewed exponential distribution)
delay_minutes = np.random.exponential(scale=25, size=n_samples).round(0)

# Create DataFrame
df = pd.DataFrame({
    "Shipment_ID": shipment_ids,
    "Distance_KM": distance_km,
    "Shipment_Weight_KG": shipment_weight_kg,
    "Carrier_Type": carrier_type,
    "Delivery_Time_Hours": delivery_time_hours,
    "Transport_Cost_USD": transport_cost_usd,
    "Delay_Minutes": delay_minutes,
})

# Save to CSV
csv_filename = "logistics_data.csv"
df.to_csv(csv_filename, index=False)
print(f"Dataset successfully saved to '{csv_filename}'.\n")

# ==========================================
# STEP 2: Descriptive Statistics
# ==========================================
print("=== DESCRIPTIVE STATISTICS ===")
numeric_cols = [
    "Distance_KM",
    "Shipment_Weight_KG",
    "Delivery_Time_Hours",
    "Transport_Cost_USD",
    "Delay_Minutes",
]
stats_summary = df[numeric_cols].describe().T[
    ["mean", "std", "min", "50%", "max"]
]
print(stats_summary.to_string())
print("\n")

# ==========================================
# STEP 3: Data Visualizations
# ==========================================
sns.set_theme(style="whitegrid")

# Figure 1: Distribution of Delivery Times & Delays
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
sns.histplot(df["Delivery_Time_Hours"], kde=True, color="skyblue", bins=25)
plt.title("Distribution of Delivery Times (Hours)", fontsize=12, fontweight="bold")
plt.xlabel("Delivery Time (Hours)")
plt.ylabel("Frequency")

plt.subplot(1, 2, 2)
sns.histplot(df["Delay_Minutes"], kde=True, color="coral", bins=25)
plt.title("Distribution of Shipment Delays (Minutes)", fontsize=12, fontweight="bold")
plt.xlabel("Delay (Minutes)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("fig1_distributions.png", dpi=300)
plt.close()
print("Saved 'fig1_distributions.png'")

# Figure 2: Correlation Heatmap
plt.figure(figsize=(8, 6))
correlation_matrix = df[numeric_cols].corr()

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1,
)
plt.title("Logistics Metrics Correlation Matrix", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.savefig("fig2_correlation_heatmap.png", dpi=300)
plt.close()
print("Saved 'fig2_correlation_heatmap.png'")

# Figure 3: Transport Cost vs. Distance by Carrier
plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=df,
    x="Distance_KM",
    y="Transport_Cost_USD",
    hue="Carrier_Type",
    style="Carrier_Type",
    s=70,
    alpha=0.8,
)
plt.title("Transport Cost vs. Distance by Carrier Type", fontsize=12, fontweight="bold")
plt.xlabel("Distance (KM)")
plt.ylabel("Transport Cost (USD)")
plt.legend(title="Carrier Type")
plt.tight_layout()
plt.savefig("fig3_cost_vs_distance.png", dpi=300)
plt.close()
print("Saved 'fig3_cost_vs_distance.png'")

print("\nAll tasks completed successfully!")