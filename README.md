# Customer Segmentation & Product Recommendation System

An end-to-end retail analytics project that groups customers using RFM and K-Means and recommends similar products using cosine similarity.

## Tech Stack
- Python
- Pandas / NumPy
- Scikit-learn
- Matplotlib / Seaborn
- SciPy
- Flask / Gunicorn
- HTML / CSS

## Project Flow

Retail Transaction Data

      ↓
      Data Cleaning
      ↓
      RFM Feature Engineering
      ↓
      Scaling + K-Means Clustering
      ↓
      Customer Segment Analysis

      ↓
      Product Purchase Vectors
      ↓
      Cosine Similarity
      ↓
      Product Recommendations
      ↓
      Flask API + Web Interface

## RFM Features

For every customer:
- Recency: days since the latest purchase
- Frequency: number of unique invoices
- Monetary: total amount spent

The EDA notebook applies log transformation and scaling before K-Means clustering. It explores four customer groups, labeled Regular, VIP, At Risk and Lost. Cluster labels should be interpreted using their RFM profiles.

## Product Recommendations

Products are represented by the quantities purchased by each customer. Cosine similarity compares these purchase vectors to find products with similar buying patterns.

The hosted demo uses sparse matrices and calculates similarity on demand. Customer segmentation is explored in the notebook.

## Live Demo

[Open the Product Recommendation Studio](https://customer-segmentation-and-recommendation-lopc.onrender.com/)

[Try an example product](https://customer-segmentation-and-recommendation-lopc.onrender.com/?product=WHITE+HANGING+HEART+T-LIGHT+HOLDER)

## Project Files

- [Customer segmentation and EDA](notebook/01_EDA.ipynb)
- [Product recommendation analysis](notebook/02_Recommendation.ipynb)
- `data/Online_Retail.csv` — retail transaction data
- `src/recommendation.py` — original recommendation functions
- `app.py` — original Flask application
- [Lightweight deployment branch](https://github.com/Kartiksingh007/Customer_Segmentation_And_Recommendation-System/tree/render-recommendation-demo) — hosted demo source

## Run Locally

### 1. Create environment

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies for the lightweight demo

From the repository root, switch to the deployment branch.

```bash
git switch render-recommendation-demo
pip install -r requirements-render.txt
```

### 3. Start the web app

Mac/Linux:

```bash
gunicorn --bind 127.0.0.1:5000 --workers 1 --threads 2 --timeout 120 render_app:app
```

Windows:

```bash
python -m flask --app render_app run --port 5000
```

Open the live demo at [https://customer-segmentation-and-recommendation-lopc.onrender.com/](https://customer-segmentation-and-recommendation-lopc.onrender.com/).

## API

The lightweight demo provides these endpoints.

- `GET /recommend?product=WHITE%20HANGING%20HEART%20T-LIGHT%20HOLDER` returns recommended products and similarity scores.
- `GET /search_suggestions?query=HEART` returns matching product names.
- `GET /health` returns service status.

## Interview Explanation

"I built a retail analytics project using transaction data. I cleaned the records, calculated RFM features for each customer and used K-Means to explore customer segments. For recommendations, I compared product purchase vectors using cosine similarity. I exposed the recommender through Flask and deployed a memory-efficient web demo on Render."

## Important

The original application on `main` builds a full similarity matrix and can use substantial memory. Use the lightweight deployment branch for the web demo. Similarity scores describe purchase-pattern similarity and do not represent purchase probabilities.
