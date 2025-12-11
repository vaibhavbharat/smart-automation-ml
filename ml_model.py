import os
import pandas as pd
import numpy as np
import joblib
from sklearn.linear_model import LinearRegression
from database import connect_db

MODEL_PATH = "temp_model.joblib"

def get_df():
    conn = connect_db()
    df = pd.read_sql_query("SELECT id, temperature, datetime FROM weather_data ORDER BY datetime ASC", conn)
    conn.close()
    return df

def prepare_features(df):
    df = df.copy()
    df = df.dropna(subset=['temperature'])
    df['time_index'] = np.arange(len(df))
    X = df[['time_index']].values
    y = df['temperature'].values
    return X, y

def train_model():
    df = get_df()
    if df.shape[0] < 5:
        print("Not enough data to train (need at least 5).")
        return None
    X, y = prepare_features(df)
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    print("Model trained and saved.")
    return model

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None

def predict_next(n=1):
    df = get_df()
    if df.empty:
        return []
    model = load_model()
    if model is None:
        model = train_model()
        if model is None:
            return []
    last_index = len(df) - 1
    future = np.arange(last_index+1, last_index+1+n).reshape(-1,1)
    preds = model.predict(future)
    return [float(round(p,2)) for p in preds]

if __name__ == '__main__':
    train_model()