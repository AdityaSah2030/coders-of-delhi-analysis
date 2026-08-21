# Coders of Delhi Analysis

An exploratory data analysis and JSON processing project focused on the Coders of Delhi community.

## Live Demo

🚀 **Project Status**
This is a standalone, pure Python EDA practice project. It has been restructured from Jupyter Notebooks to a production-ready Python package.

---

## Overview

This project explores and cleans JSON datasets related to the Coders of Delhi community. It involves data extraction, transformation, and structural analysis of complex nested JSON objects.

The main purpose of the project is to build strong foundational skills in data cleaning and unstructured data processing, critical for real-world data science workflows, using pure Python without relying on external libraries like pandas or NumPy.

---

## Key Features

### Data Processing

- Extract and parse nested JSON datasets
- Data cleaning and missing value handling
- Transforming unstructured data into structured formats
- Exploring relationship dynamics ("People you may know")

### Analysis

- Demographic insights and summaries
- Pattern recognition within community interaction data (recommender system logic)

---

## Tech Stack

### Data Analysis

- Pure Python (Standard Library Only)
- JSON Processing
- Data Structures

### Development Tools

- Git
- VS Code
- `unittest` for automated testing

---

## Project Structure

```text
coders-of-delhi-analysis/
│
├── data/
│   ├── raw/
│   │   ├── data.json
│   │   ├── data2.json
│   │   └── massive_data.json
│   └── processed/
│       └── cleaned_massive_data.json
│
├── src/
│   └── coders_of_delhi/
│       ├── __init__.py
│       ├── data_cleaner.py
│       ├── data_loader.py
│       └── recommender.py
│
├── tests/
│   ├── __init__.py
│   ├── test_data_cleaner.py
│   └── test_recommender.py
│
├── main.py
└── README.md
```

---

## Workflow

### 1. Data Loading (`src/coders_of_delhi/data_loader.py`)

Raw JSON files are loaded and parsed into Python dictionary structures.

### 2. Data Cleaning (`src/coders_of_delhi/data_cleaner.py`)

Missing fields, nested complexities, and malformed entries are standardized. Invalid and inactive users are removed, and duplicate entries are cleared.

### 3. Feature Extraction (`src/coders_of_delhi/recommender.py`)

Specific elements such as "People you may know" and "Pages you might like" are extracted and analyzed using custom recommendation logic.

### 4. Insight Generation (`main.py`)

Data is processed sequentially from loading to generating output recommendations.

---

## Installation & Usage

### Clone Repository

```bash
git clone https://github.com/AdityaSah2030/coders-of-delhi-analysis.git
cd coders-of-delhi-analysis
```

### Run the Project

You can run the end-to-end pipeline simply by executing the `main.py` script:

```bash
python main.py
```

### Run Tests

To ensure the logic is working correctly, run the provided unit tests:

```bash
python -m unittest discover tests
```

---

## License

This project is licensed under the MIT License.

---

### ⭐ If you found this project useful, consider giving it a star on GitHub.
