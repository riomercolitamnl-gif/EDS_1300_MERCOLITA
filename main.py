import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import skew
from matplotlib.animation import FuncAnimation

import warnings
warnings.filterwarnings("ignore")

# %%
try:
    
    df = pd.read_csv(
        'data/household_power_consumption.txt',
        sep=';',
        low_memory=False,
        na_values=['?']
    )

    print("Dataset Loaded Successfully!")
    
    display(df.head())

except Exception as e:
    print("Error:", e)

# %%
print("Missing Values:")
print(df.isnull().sum())

# Remove Missing Values
df.dropna(inplace=True)

# Remove Duplicates
duplicates = df.duplicated().sum()

print("\nDuplicate Rows:", duplicates)

df.drop_duplicates(inplace=True)

# Combine Date and Time
df['Datetime'] = pd.to_datetime(
    df['Date'] + ' ' + df['Time'],
    dayfirst=True
)

# Convert Numeric Columns
numeric_columns = [
    'Global_active_power',
    'Global_reactive_power',
    'Voltage',
    'Global_intensity',
    'Sub_metering_1',
    'Sub_metering_2',
    'Sub_metering_3'
]

for col in numeric_columns:
    
    df[col] = pd.to_numeric(
        df[col],
        errors='coerce'
    )

df.dropna(inplace=True)

# =================================================
# UNIQUE FILTER LOGIC
# =================================================

df = df[
    (df['Datetime'].dt.year == 2009) &
    (df['Datetime'].dt.hour >= 18) &
    (df['Voltage'] < 235)
]

print("\nDataset Cleaned Successfully!")

print("Remaining Rows:", len(df))

# %%
df.to_csv(
    'data/dataset_cleaned.csv',
    index=False
)

print("Cleaned dataset saved successfully!")

# %%
voltage = df['Voltage'].values

mean_val = np.mean(voltage)
median_val = np.median(voltage)
std_val = np.std(voltage)
variance_val = np.var(voltage)

print("========== DESCRIPTIVE STATISTICS ==========")

print(f"Mean Voltage: {mean_val:.2f}")
print(f"Median Voltage: {median_val:.2f}")
print(f"Standard Deviation: {std_val:.2f}")
print(f"Variance: {variance_val:.2f}")

print("\nENGINEERING INTERPRETATION:")

print("The mean voltage represents the average")
print("operating voltage level of the electrical grid.")

print("\nA high standard deviation indicates")
print("voltage instability and fluctuation")
print("within the power system.")

# %%
skewness = skew(df['Voltage'])

print("========== DISTRIBUTION ANALYSIS ==========")

print(f"Skewness: {skewness:.2f}")

# =================================================
# OUTLIER DETECTION USING IQR
# =================================================

Q1 = df['Voltage'].quantile(0.25)
Q3 = df['Voltage'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df['Voltage'] < lower) |
    (df['Voltage'] > upper)
]

print(f"Outliers Detected: {len(outliers)}")

print("\nENGINEERING INTERPRETATION:")

print("Positive skewness may indicate")
print("sudden voltage spikes within the grid.")

print("\nOutliers may represent abnormal")
print("power disturbances or unstable")
print("electrical load conditions.")

# %%
columns = [
    'Global_active_power',
    'Global_reactive_power',
    'Voltage',
    'Global_intensity'
]

correlation = df[columns].corr()

print("========== CORRELATION ANALYSIS ==========")

print(correlation)

print("\nENGINEERING INTERPRETATION:")

print("Strong positive correlation between")
print("active power and current intensity")
print("suggests increasing electrical demand.")

# %%
plt.figure(figsize=(8,6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.savefig('outputs/heatmap.png')

plt.show()

# %%
plt.figure(figsize=(8,5))

plt.hist(
    df['Voltage'],
    bins=30
)

plt.title("Voltage Distribution Histogram")
plt.xlabel("Voltage")
plt.ylabel("Frequency")

plt.savefig('outputs/histogram.png')

plt.show()

# %%
plt.figure(figsize=(8,5))

sns.boxplot(
    y=df['Voltage']
)

plt.title("Voltage Boxplot")

plt.savefig('outputs/boxplot.png')

plt.show()

# %%
plt.figure(figsize=(8,5))

plt.scatter(
    df['Global_active_power'],
    df['Voltage'],
    alpha=0.5
)

plt.title("Power vs Voltage")

plt.xlabel("Global Active Power")
plt.ylabel("Voltage")

plt.savefig('outputs/scatterplot.png')

plt.show()

# %%
from IPython.display import HTML

sample = df.head(200)

fig, ax = plt.subplots(figsize=(8,5))

x = []
y = []

def animate(i):

    x.append(i)
    y.append(sample['Voltage'].iloc[i])

    ax.clear()

    ax.plot(x, y)

    ax.set_title("Voltage Fluctuation Over Time")
    ax.set_xlabel("Time")
    ax.set_ylabel("Voltage")

ani = FuncAnimation(
    fig,
    animate,
    frames=100,
    interval=100
)

# SAVE AS GIF
ani.save(
    'outputs/animation_voltage.gif',
    writer='pillow'
)

# DISPLAY ANIMATION
HTML(ani.to_jshtml())

# %%
from IPython.display import HTML

sample = df.head(200)

fig, ax = plt.subplots(figsize=(8,5))

def animate(i):

    ax.clear()

    ax.hist(
        sample['Global_active_power'].iloc[:i+1],
        bins=20
    )

    ax.set_title("Power Distribution Animation")
    ax.set_xlabel("Global Active Power")
    ax.set_ylabel("Frequency")

ani = FuncAnimation(
    fig,
    animate,
    frames=100,
    interval=100
)

# SAVE AS GIF
ani.save(
    'outputs/animation_power.gif',
    writer='pillow'
)

# DISPLAY ANIMATION
HTML(ani.to_jshtml())

# %%
# =========================================================
# ENGINEERING INTERPRETATION REPORT
# =========================================================

print("="*70)
print("ENGINEERING INTERPRETATION REPORT")
print("="*70)

# =========================================================
# 1. VOLTAGE DESCRIPTIVE ANALYSIS
# =========================================================

voltage = df['Voltage'].values

mean_voltage = np.mean(voltage)
median_voltage = np.median(voltage)
std_voltage = np.std(voltage)
variance_voltage = np.var(voltage)

print("\n1. VOLTAGE DESCRIPTIVE ANALYSIS")

print(f"""
The average voltage of the filtered power telemetry
dataset is {mean_voltage:.2f} volts.

The median voltage value is {median_voltage:.2f} volts,
indicating the central operating condition of the
electrical distribution system.

The standard deviation is {std_voltage:.2f}, while the
variance is {variance_voltage:.2f}.

These values indicate the degree of voltage fluctuation
within the smart grid environment. A higher standard
deviation suggests unstable electrical behavior and
possible load variation across the monitored system.
""")

# =========================================================
# 2. DISTRIBUTION ANALYSIS
# =========================================================

skewness = skew(df['Voltage'])

print("\n2. DISTRIBUTION ANALYSIS")

print(f"""
The computed skewness value is {skewness:.2f}.

This metric evaluates the asymmetry of voltage
distribution within the power telemetry dataset.

A positive skewness indicates the presence of sudden
voltage spikes and irregular electrical disturbances.

This behavior may suggest unstable grid conditions,
power demand fluctuations, or transient operational
events within the electrical infrastructure.
""")

# =========================================================
# 3. OUTLIER ANALYSIS
# =========================================================

Q1 = df['Voltage'].quantile(0.25)
Q3 = df['Voltage'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df['Voltage'] < lower) |
    (df['Voltage'] > upper)
]

print("\n3. OUTLIER ANALYSIS")

print(f"""
A total of {len(outliers)} voltage outliers were
detected using the Interquartile Range (IQR) method.

These abnormal values represent electrical conditions
outside the expected operational boundaries of the
power grid.

Outliers may indicate:
- sudden power surges,
- unstable load demand,
- transmission irregularities,
- or temporary grid disturbances.

Engineering monitoring systems should further
investigate these anomalies to maintain grid stability
and operational safety.
""")

# =========================================================
# 4. CORRELATION ANALYSIS
# =========================================================

correlation_value = df[
    ['Global_active_power', 'Global_intensity']
].corr().iloc[0,1]

print("\n4. CORRELATION ANALYSIS")

print(f"""
The correlation between Global Active Power and
Global Intensity is {correlation_value:.2f}.

This relationship measures how electrical power demand
affects the current intensity within the smart grid
system.

A strong positive correlation suggests that increases
in active power consumption are directly associated
with higher electrical current flow.

This behavior is expected in electrical engineering
systems and confirms the operational consistency of
the telemetry dataset.
""")

# =========================================================
# 5. COMPARATIVE ANALYSIS
# =========================================================

df['Period'] = np.where(
    df['Datetime'].dt.hour < 12,
    'Morning',
    'Night'
)

comparison = df.groupby('Period')['Voltage'].mean()

print("\n5. COMPARATIVE ANALYSIS")

print(f"""
The average voltage during Morning periods is
{comparison.get('Morning', 0):.2f} volts.

The average voltage during Night periods is
{comparison.get('Night', 0):.2f} volts.

This comparison demonstrates how voltage behavior
changes across different operational periods of the
electrical grid.

Voltage variations between time periods may indicate:
- changing consumer demand,
- peak-hour electrical loading,
- and varying transmission efficiency conditions.

These findings are important for smart grid monitoring
and load-balancing optimization.
""")

# =========================================================
# 6. VISUALIZATION INTERPRETATION
# =========================================================

print("\n6. VISUALIZATION ANALYSIS")

print("""
The generated histogram, boxplot, scatterplot, and
heatmap visualizations provide graphical insight into
the behavior of the smart grid telemetry dataset.

The histogram illustrates the distribution pattern of
voltage values across the filtered dataset.

The boxplot highlights voltage spread and visually
identifies abnormal outlier conditions.

The scatterplot demonstrates the relationship between
Global Active Power and Voltage behavior.

The correlation heatmap reveals the strength and
direction of relationships among electrical variables
within the monitored system.
""")

# =========================================================
# 7. ANIMATION ANALYSIS
# =========================================================

print("\n7. ANIMATION ANALYSIS")

print("""
The animated visualizations provide a dynamic
representation of power system behavior over time.

Animation 1 demonstrates voltage fluctuation trends,
allowing engineers to observe changing operational
conditions within the electrical grid.

Animation 2 visualizes the evolving distribution of
Global Active Power values, highlighting changes in
electrical demand patterns throughout the monitored
time period.

These animations improve temporal analysis and assist
in identifying unstable grid behavior and load
variations.
""")

# =========================================================
# FINAL CONCLUSION
# =========================================================

print("\n8. FINAL ENGINEERING CONCLUSION")

print("""
The engineering data pipeline successfully performed
data ingestion, cleaning, filtering, statistical
analysis, and visualization of smart grid telemetry
data.

The results indicate the presence of voltage
fluctuations, measurable correlations among electrical
variables, and detectable abnormal operational events.

The implemented Python-based analytics system
demonstrates the effectiveness of automated data
processing techniques for smart grid monitoring,
engineering diagnostics, and future predictive
maintenance applications.
""")

print("="*70)
print("INTERPRETATION REPORT COMPLETED")
print("="*70)


