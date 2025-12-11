from flask import Flask, render_template, jsonify
from database import create_table
from process_data import analyze_data
from ml_model import predict_next

app = Flask(__name__)

@app.route('/')
def index():
    stats = analyze_data()
    forecast = predict_next(n=1)
    next_pred = forecast[0] if len(forecast) > 0 else None
    return render_template("dashboard.html", data=stats, next_pred=next_pred)

@app.route('/api/data')
def api_data():
    stats = analyze_data()
    return jsonify(stats)

if __name__ == '__main__':
    create_table()
    app.run(debug=True)