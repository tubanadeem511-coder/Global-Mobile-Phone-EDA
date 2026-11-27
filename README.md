# 📱 Global Mobile Phone EDA

An exploratory data analysis project and interactive Streamlit dashboard for global mobile-device specifications and prices.

## 📌 Project Overview

Global Mobile Phone EDA explores a dataset of 6,620 mobile-device product records with 168 specification-related columns. The project first performs data cleaning and exploratory analysis in a Jupyter notebook, then presents selected findings in an interactive Streamlit dashboard.

The analysis covers prices, ratings, device types, brands, battery capacity, display size, RAM, storage, weight, release years, and relationships between numeric specifications.

## 🎯 Project Objective

The main objectives of this project are:

- Explore and clean mobile-device specification data.
- Understand the distribution of prices and hardware features.
- Compare devices across categories and brands.
- Study relationships between price, rating, battery capacity, and other specifications.
- Present the findings through clear charts and an interactive dashboard.
- Demonstrate a complete student-level EDA workflow in Python.

## 📊 Dataset

The project uses:

```text
Global_Mobile_Phone_Specifications_and_Prices_2026.csv
```

- **Records:** 6,620
- **Columns:** 168
- **Data type:** Mobile-device listings with specifications and prices
- **Main fields:** Name, price, release information, operating system, display, camera, RAM, battery, rating, brand, and device type

The source is a scraped product-listing dataset. It contains many sparse and duplicated fields because information is collected from several specification tables. The project therefore uses selected fields for analysis and does not treat the file as a complete global market census.

## 🔍 Key EDA Analysis

The executed notebook answers eight main questions:

1. What does the distribution of device prices look like?
2. Which device types are most common?
3. Which brands have the largest number of listed products?
4. How does battery capacity relate to price?
5. Is product rating related to price?
6. How does display size vary across device types?
7. Which device type has the highest average price?
8. How has the number of listed products changed by release year?

The notebook includes:

- Dataset overview and data inspection
- Missing-value and duplicate-record checks
- Extraction of numeric values from text-based specifications
- Conversion of release information into datetime and release-year fields
- Univariate charts for prices, brands, and device categories
- Bivariate charts and a correlation heatmap
- Box plots for group comparisons
- Release-year trend analysis
- Written answers and observations for the eight questions

## 💡 Main Insights / Findings

The notebook's documented findings include:

- Smartphones are the most common category, with 5,447 listed products.
- Vivo has the largest number of listed products among the brands.
- Device prices are strongly right-skewed. Most products are in lower or mid-price ranges, while a smaller premium segment creates high-price outliers.
- Battery capacity has a Pearson correlation of approximately 0.23 with price, so its linear relationship with price is limited.
- Rating and price have a Pearson correlation of approximately 0.62, showing a positive moderate or strong linear association in the analyzed sample.
- Larger-screen categories, especially tablets, generally have higher display-size distributions than smartphones and smaller wearable categories.
- Tablets have the highest average listed price among device types with available price values.
- The number of listings varies substantially by release year. This reflects the coverage of the source dataset and should not be read as total global market sales.

These findings describe association and patterns in the available listing data. They do not establish cause or represent official market totals.

## 🖥️ Dashboard Features

The Streamlit dashboard includes:

- Interactive sidebar filters for:
  - Device type
  - Brand
  - Price range
- KPI cards for:
  - Number of filtered products
  - Average price
  - Median rating
  - Median battery capacity
- An **Overview** tab with:
  - Price distribution
  - Device mix
  - Top 12 brands
- A **Market & Pricing** tab with:
  - Battery capacity versus price
  - Battery-price correlation
  - Price comparison by device type
  - Product count by release year
- A **Specifications** tab with:
  - Battery capacity distribution
  - Numeric correlation heatmap
  - Median specification comparison across device categories
- A **Data Explorer** tab with:
  - Filtered row and column counts
  - Missing-cell count
  - Filtered data table
  - Download button for the filtered CSV
- Automatically updated key findings based on the selected filters

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook

## 📁 Project Structure

```text
Global_Mobile_Phone_Specifications_and_Prices_2026/
├── app.py
├── Global_Mobile_Phone_EDA_Assignment_EXECUTED.ipynb
├── Global_Mobile_Phone_Specifications_and_Prices_2026.csv
├── requirements.txt
└── README.md
```

## ⚙️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/tubanadeem511-coder/Global-Mobile-Phone-EDA.git
cd Global-Mobile-Phone-EDA
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install the required packages

```bash
python -m pip install -r requirements.txt
```

## 🚀 How to Run the Streamlit Dashboard

From the project folder, run:

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

## 🌐 Live Demo

[Open the live Streamlit dashboard](https://global-mobile-phone-eda-tubanadeem.streamlit.app/)

## 🔗 GitHub Repository

[Global Mobile Phone EDA](https://github.com/tubanadeem511-coder/Global-Mobile-Phone-EDA)

## 🚧 Future Improvements

Possible improvements for future versions include:

- Clean and standardize more source columns.
- Remove or investigate duplicated records.
- Add a formal missing-data and data-quality report.
- Add model-based price analysis.
- Create additional brand and device-category comparisons.
- Improve handling of sparse and inconsistent specifications.
- Add support for additional data filters and export formats.

## 👤 Author

**GitHub:** [tubanadeem511-coder](https://github.com/tubanadeem511-coder)
