<div align="center">

# 🏦 Bank Financial Performance Dashboard (2020-2025)

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Gradio](https://img.shields.io/badge/Framework-Gradio-orange.svg)](https://gradio.app/)
[![Plotly](https://img.shields.io/badge/Visualization-Plotly-blue.svg)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**A comprehensive interactive dashboard for analyzing bank financial health and performance trends.**

[Features](#features) · [Tech Stack](#tech-stack) · [Getting Started](#getting-started) · [Architecture](#architecture)

</div>

## Screenshot

![Dashboard Screenshot](screenshot.webp)

## About

This project provides a sophisticated interactive dashboard to visualize and analyze bank financial data from 2020 to 2025. It transforms raw CSV data into actionable insights through real-time KPIs and dynamic visualizations, helping stakeholders monitor profitability, balance sheet health, and efficiency ratios.

### Key Features

- **Summary KPIs**: Instant visibility into Total Revenue, Net Income, Total Assets, and ROE for the latest reporting period.
- **Profitability Analysis**: Interactive line charts tracking Revenue, Expenses, and Net Income trends over time.
- **Efficiency Monitoring**: Visualization of ROA, ROE, and Efficiency Ratio to assess operational performance.
- **Balance Sheet Insights**: Stacked bar charts showing the composition of Liabilities vs. Shareholders' Equity.
- **Raw Data Access**: Integrated data table for granular inspection of the underlying financial records.

## Tech Stack

| Category | Technology |
|----------|------------|
| **Frontend/UI** | [Gradio](https://gradio.app/) |
| **Data Processing** | [Pandas](https://pandas.pydata.org/) |
| **Visualization** | [Plotly Express](https://plotly.com/python/plotly-express/) & [Plotly Graph Objects](https://plotly.com/python/graph-objects/) |
| **Language** | [Python 3.11](https://www.python.org/) |

## Architecture

```ascii
+-------------------------------------------------------+
|                    User Interface                     |
|      (Gradio Blocks: Tabs, Rows, Plots, Dataframe)    |
+---------------------------+---------------------------+
                            |
                            v
+---------------------------+---------------------------+
|                  Dashboard Logic                      |
|    (KPI Calculation, Plotly Figure Generation)        |
+---------------------------+---------------------------+
                            |
                            v
+---------------------------+---------------------------+
|                  Data Access Layer                    |
|             (Pandas DataFrame Loading)                |
+---------------------------+---------------------------+
                            |
                            v
+-------------------------------------------------------+
|                    Data Source                        |
|          (bank_financial_mock_data.csv)               |
+-------------------------------------------------------+
```

## Project Structure

```
.
├── dashboard.py                 # Main application script
├── README.md                    # Project documentation
├── screenshot.webp              # Dashboard preview image
└── upload/
    └── bank_financial_mock_data.csv  # Financial dataset
```

## Getting Started

### Prerequisites

- Python 3.11+
- pip (Python package installer)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/bank-financial-dashboard.git
   cd bank-financial-dashboard
   ```

2. Install the required dependencies:
   ```bash
   pip install gradio pandas plotly
   ```

### Running the Dashboard

Launch the dashboard locally by running:

```bash
python dashboard.py
```

The dashboard will be available at `http://localhost:7860`.

## Developed By

**Tertiary Infotech Academy Pte. Ltd.**

## Acknowledgements

- [Gradio](https://gradio.app/) for the excellent web interface framework.
- [Plotly](https://plotly.com/) for the powerful interactive graphing library.
- [Pandas](https://pandas.pydata.org/) for seamless data manipulation.

---
<div align="center">
Give a ⭐️ if this project helped you!
</div>
