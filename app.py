from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
ROOT = Path(__file__).resolve().parent
FEATURES = ['Time'] + [f'V{i}' for i in range(1,29)] + ['Amount']
app=Flask(__name__); app.config['MAX_CONTENT_LENGTH']=20*1024*1024
@app.get('/')
def index(): return render_template('index.html')
@app.get('/demo')
def demo(): return send_file(ROOT/'DataSet/sample_transactions.csv',as_attachment=True)
@app.post('/predict')
def predict():
    try:
        f=request.files.get('file')
        if not f: return jsonify(error='Upload a CSV file.'),400
        df=pd.read_csv(f)
        if df.empty or len(df)>50000: raise ValueError('CSV must contain 1–50,000 rows.')
        missing=set(FEATURES)-set(df.columns)
        if missing: raise ValueError('Missing columns: '+', '.join(sorted(missing)))
        x=df[FEATURES].apply(pd.to_numeric,errors='raise')
        if not np.isfinite(x.to_numpy()).all(): raise ValueError('All features must be finite numbers.')
        bundle=joblib.load(ROOT/'model.pkl')
        p=bundle['model'].predict_proba(x)[:,1]
        rows=[{'id':i+1,'amount':float(a),'risk':round(float(s)*100,2),'status':'Suspected fraud' if s>=.5 else 'Normal'} for i,(a,s) in enumerate(zip(x.Amount,p))]
        return jsonify(rows=rows)
    except FileNotFoundError: return jsonify(error='Train the model first: run notebook.ipynb'),503
    except (ValueError,TypeError) as e: return jsonify(error=str(e)),400
@app.errorhandler(413)
def too_large(e): return jsonify(error='File exceeds 20 MB.'),413
if __name__=='__main__': app.run(port=5002)
