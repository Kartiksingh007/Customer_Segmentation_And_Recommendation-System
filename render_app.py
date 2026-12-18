"""Render-friendly product recommender using sparse customer purchase vectors."""
from pathlib import Path
from difflib import get_close_matches

import numpy as np
import pandas as pd
from flask import Flask, jsonify, render_template, request
from scipy.sparse import coo_matrix, diags

ROOT = Path(__file__).resolve().parent


class Catalog:
    def __init__(self, path):
        data = pd.read_csv(path, encoding='utf-8')
        data = data.dropna(subset=['CustomerID', 'Description'])
        data = data[(data['Quantity'] > 0) & (data['UnitPrice'] > 0)].drop_duplicates()
        products, names = pd.factorize(data['Description'], sort=True)
        customers, customer_names = pd.factorize(data['CustomerID'], sort=True)
        matrix = coo_matrix(
            (data['Quantity'].to_numpy(dtype=np.float32), (products, customers)),
            shape=(len(names), len(customer_names)), dtype=np.float32,
        ).tocsr()
        matrix.sum_duplicates()
        norms = np.sqrt(np.asarray(matrix.multiply(matrix).sum(axis=1)).ravel())
        self.matrix = (diags(1 / np.maximum(norms, 1e-12)) @ matrix).tocsr()
        self.names = list(names)
        self.lookup = {name.casefold(): i for i, name in enumerate(self.names)}
        self.examples = data['Description'].value_counts().head(6).index.tolist()

    def suggestions(self, query, limit=8):
        query = query.casefold().strip()
        if not query:
            return self.examples[:limit]
        matches = [name for name in self.names if query in name.casefold()]
        if matches:
            return matches[:limit]
        return get_close_matches(query, self.lookup, n=limit, cutoff=0.35)

    def recommend(self, query, limit=5):
        index = self.lookup.get(query.strip().casefold())
        if index is None:
            return None
        scores = (self.matrix @ self.matrix.getrow(index).T).toarray().ravel()
        order = np.argsort(-scores, kind='stable')
        return [
            {'name': self.names[i], 'score': round(float(scores[i]), 4)}
            for i in order if i != index and scores[i] > 0
        ][:limit]


app = Flask(__name__)
catalog = Catalog(ROOT / 'data' / 'Online_Retail.csv')


@app.get('/')
def home():
    query = request.args.get('product', '').strip()[:250]
    results = catalog.recommend(query) if query else None
    suggestions = catalog.suggestions(query) if query and results is None else []
    return render_template('render_demo.html', query=query, results=results,
                           suggestions=suggestions, examples=catalog.examples)


@app.get('/recommend')
def recommend():
    query = request.args.get('product', '').strip()[:250]
    results = catalog.recommend(query) if query else None
    if results is None:
        return jsonify(error='Product not found', suggestions=catalog.suggestions(query)), 404
    return jsonify(results)


@app.get('/search_suggestions')
def search_suggestions():
    return jsonify(catalog.suggestions(request.args.get('query', '')[:250]))


@app.get('/health')
def health():
    return jsonify(status='ok', products=len(catalog.names))
