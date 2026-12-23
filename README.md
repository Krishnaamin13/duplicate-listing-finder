# 🔎 Duplicate Listing Finder

A product duplicate detection system that identifies identical products listed by different sellers across an online marketplace using text preprocessing, TF-IDF vectorization, cosine similarity, and intelligent grouping.

## 📌 1. Problem Statement

Online marketplaces often contain multiple listings of the same product from different sellers. These duplicate listings make product catalogs difficult to manage and can negatively affect search quality and user experience.

The objective of this project is to analyze 500 product listings, identify listings referring to the same underlying product, group duplicate listings, and generate reports containing product groups and matching information.

The system aims to reduce both false positives and false negatives by combining text similarity with brand, category, and model-number checks.

## 🎯 2. Project Objectives

- Process a dataset containing 500 product listings.
- Identify duplicate products across different sellers.
- Group listings belonging to the same product.
- Calculate similarity scores for accepted matches.
- Generate reports containing all product groups and duplicate listings.
- Provide an interactive interface to upload datasets and view results.

## 🛠️ 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data loading and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| Streamlit | Interactive web application |
| Git & GitHub | Version control and project hosting |

## ⚙️ 4. Methodology

### Step 1: Data Loading

The system loads product listing information from a CSV file.

Important fields include:
- Product ID
- Brand
- Category
- Product title
- Product details

### Step 2: Text Preprocessing

The text data is cleaned before comparison.

Operations include:
- Converting text to lowercase.
- Removing special characters.
- Removing extra whitespace.
- Handling missing values.
- Combining product titles and details.

### Step 3: TF-IDF Vectorization

The system uses two types of TF-IDF representations:

**Character-level TF-IDF**
- Uses character n-grams (3–5).
- Helps identify similarities despite small spelling differences.
- Handles variations in product names and descriptions.

**Word-level TF-IDF**
- Uses unigrams and bigrams.
- Captures meaningful words and phrases.
- Helps compare product descriptions.

### Step 4: Candidate Filtering

Before calculating similarity, the system applies filtering rules:

- Listings must have matching brands.
- Listings must have matching categories.
- Conflicting model numbers are excluded when both listings contain model-number tokens.

This reduces unnecessary comparisons and helps avoid incorrect matches.

### Step 5: Cosine Similarity

Cosine similarity measures the similarity between two product text vectors.

The system combines both similarity scores using the following weights:

- Character similarity: 60%
- Word similarity: 40%

The combined similarity score is compared against a threshold of 0.72.

Listings meeting or exceeding the threshold are considered potential duplicate matches.

### Step 6: Product Grouping

The system uses the Union-Find (Disjoint Set Union) algorithm to group connected matching listings.

Each group receives a unique identifier, such as G001, G002, and G003.

This allows multiple listings belonging to the same product to be grouped together.

## 📊 5. Results

The system was tested on the provided dataset containing 500 product listings.

| Metric | Result |
|---|---:|
| Total Listings | 500 |
| Distinct Product Groups | 314 |
| Groups with Multiple Listings | 79 |
| Matched Pairs | 278 |
| Average Accepted Pair Similarity | 80.86%