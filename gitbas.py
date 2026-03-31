from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

@app.route('/api/data-summary')
def get_summary():
    try:
        # 1. Load the data (read_csv)
        df = pd.read_csv("survey_responses.csv")
        
        # 2. Get summary statistics (describe)
        # We use .to_dict() because Flask needs a dictionary to return JSON
        summary = df.describe().to_dict()
        
        return jsonify({
            "status": "success",
            "data": summary
        })
    except FileNotFoundError:
        return jsonify({"error": "CSV file not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)