from flask import Flask, render_template, jsonify
import csv
from collections import defaultdict
from datetime import datetime
import os

app = Flask(__name__)

def load_csv_data():
    import csv
    from collections import defaultdict
    from datetime import datetime

    grouped = defaultdict(list)

    # app.py のあるディレクトリを基準にする
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, 'data', 'locations.csv')

    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                grouped[row["name"]].append({
                    "lat": float(row["lat"]),
                    "lon": float(row["lon"]),
                    "type": row.get("type", "unknown"),
                    "timestamp": row["timestamp"]
                })
            except ValueError:
                continue

    for name in grouped:
        grouped[name].sort(key=lambda x: datetime.strptime(x["timestamp"], "%Y-%m-%d %H:%M:%S"))

    return grouped


@app.route('/')
def index():
    return render_template('map.html')

@app.route('/locations')
def get_locations():
    return jsonify(load_csv_data())

if __name__ == '__main__':
    app.run(debug=True)
