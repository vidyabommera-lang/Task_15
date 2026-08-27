# Task 15 – Data Analysis Capstone Project

## Novexa Technologies

### Project Objective
Analyze a real-world online retail dataset to understand sales performance, customer behavior, product demand, returns, and high-value customers.

### Business Problem
The analysis answers:
- Which products and countries generate the most revenue?
- How does revenue change over time?
- Which customers contribute the most revenue?
- When are sales strongest?
- Which products show high return activity?
- What data-quality or operational anomalies should be investigated?

### Dataset
**UCI Online Retail II** – public dataset.

Dataset URL:
https://archive.ics.uci.edu/ml/machine-learning-databases/00502/online_retail_II.xlsx

The notebook downloads the dataset automatically, so the large raw dataset does not need to be committed to GitHub.

### Tools
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

### Workflow
1. Define business problem
2. Load dataset
3. Inspect structure and data types
4. Handle duplicates and missing values
5. Create Revenue and Return indicators
6. Filter valid sales transactions
7. Calculate KPIs
8. Perform EDA
9. Create 10 visualizations
10. Analyze customers, products, countries and returns
11. Generate business recommendations

### Visualizations
1. Monthly Revenue
2. Top 10 Countries by Revenue
3. Top 10 Products by Revenue
4. Top 10 Products by Units Sold
5. Revenue Distribution
6. Quantity vs Price
7. Revenue by Weekday
8. Revenue by Hour
9. Customer Revenue Distribution
10. Correlation Matrix

### Repository Structure
```text
Task15_Data_Analysis_Capstone/
├── Task15_Data_Analysis_Capstone.ipynb
├── Task15_Data_Analysis_Capstone.py
├── Task15_Data_Analysis_Capstone_Report.md
├── Task15_Data_Analysis_Capstone_Presentation.md
├── requirements.txt
├── .gitignore
└── README.md
```

### How to Run

#### Google Colab
Upload `Task15_Data_Analysis_Capstone.ipynb` to Google Colab and run all cells.

#### Local Python
```bash
pip install -r requirements.txt
python Task15_Data_Analysis_Capstone.py
```

### Expected Outcome
A portfolio-ready analysis demonstrating data cleaning, preprocessing, EDA, visualization, customer/product analysis, and business insight generation.
