# Customer Segmentation & Product Recommendation System

A retail analytics portfolio project exploring transaction data and recommending products based on customer purchase patterns. The recommendation engine uses cosine similarity on product purchase vectors.

## Live demo

[Open Product Recommendation Studio](https://customer-segmentation-and-recommendation-lopc.onrender.com/)

[Try an example recommendation](https://customer-segmentation-and-recommendation-lopc.onrender.com/?product=WHITE+HANGING+HEART+T-LIGHT+HOLDER)

Search for a product or select a popular example to explore similar products and their similarity scores. The free hosted service may take a little time to wake up after inactivity.

## Project highlights

- Clean retail transactions by filtering missing customer IDs, invalid quantities and prices, and duplicate rows.
- Explore retail data and recommendation methods in the project notebooks.
- Compare products using customer purchase quantities and cosine similarity.
- Serve recommendations through a Flask web interface and API.
- Use sparse vectors and calculate scores on demand in the [lightweight deployment branch](https://github.com/Kartiksingh007/Customer_Segmentation_And_Recommendation-System/tree/render-recommendation-demo).

## Technology

Python, pandas, NumPy, scikit-learn, Flask and Gunicorn. The lightweight deployment also uses SciPy sparse matrices.

## Repository guide

| Path | Purpose |
| --- | --- |
| `notebook/01_EDA.ipynb` | Exploratory data analysis |
| `notebook/02_Recommendation.ipynb` | Recommendation analysis |
| `data/Online_Retail.csv` | Retail transaction data |
| `src/recommendation.py` | Data preparation and similarity functions |
| `app.py` | Original Flask application |
| `templates/index.html` | Original web interface |

## Run the lightweight demo locally

From the cloned repository, switch to the deployment branch and install its dependencies.

```bash
git switch render-recommendation-demo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-render.txt
gunicorn --bind 127.0.0.1:5000 --workers 1 --threads 2 --timeout 120 render_app:app
```

Open http://127.0.0.1:5000 in your browser. On Windows, activate the environment with `.venv\\Scripts\\activate`.

## Demo API

The lightweight branch exposes the following endpoints.

- `GET /recommend?product=WHITE%20HANGING%20HEART%20T-LIGHT%20HOLDER` returns similar products and scores.
- `GET /search_suggestions?query=HEART` returns matching product names.
- `GET /health` returns service status.

The original `app.py` on `main` builds a full similarity matrix, which can require substantial memory. The hosted demo uses the lightweight branch.
