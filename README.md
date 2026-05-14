# Engineering Data Systems Pipeline
## GRD-03: Grid Frequency Volatility

### Student Information
- Student Number: 1300
- Surname: MERCOLITA

---

# Project Overview

This project implements a Python-based Engineering Data Systems Pipeline focused on Smart Grid Telemetry Analytics and Voltage Fluctuation Detection.

The study analyzes electrical telemetry variables such as:
- Global Active Power
- Global Reactive Power
- Voltage
- Global Intensity
- Sub Metering Measurements

The pipeline performs automated:
- Data ingestion
- Data cleaning
- Missing value handling
- Duplicate removal
- Statistical analysis
- Correlation analysis
- Outlier detection
- Distribution analysis
- Static visualization
- Animated visualization

The system utilizes automated Python analytics to evaluate voltage instability, electrical demand behavior, and abnormal operational conditions within smart grid environments.

---

# Dataset Used

Dataset:
Household Electric Power Consumption Dataset

Source:
https://www.kaggle.com/datasets/uciml/electric-power-consumption-data-set

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Pillow
- Jupyter Notebook

---

# Project Structure

```text
EDS_1300_MERCOLITA/
│
├── data/
│   ├── household_power_consumption.txt
│   └── dataset_cleaned.csv
│
├── outputs/
│   ├── histogram.png
│   ├── boxplot.png
│   ├── scatterplot.png
│   ├── heatmap.png
│   ├── animation_voltage.gif
│   └── animation_power.gif
│
├── main.ipynb
├── requirements.txt
└── README.md

Original dataset downloaded from Kaggle:
https://www.kaggle.com/datasets/uciml/electric-power-consumption-data-set