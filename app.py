from flask import Flask, render_template, jsonify, send_file
import os
import traceback
from scraper import scrape_starlink

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/scrape", methods=["POST"])
def scrape():
    try:
        data, live_total = scrape_starlink()
        # Calculate accurate total from all scraped data rows
        computed_total = sum(row["Usage_GB"] for row in data)
        computed_total_str = f"{computed_total:.2f} GB"
        return jsonify({
            "success": True,
            "total_usage": computed_total_str,
            "live_total": live_total,
            "data": data
        })
    except Exception as e:
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)})

@app.route("/api/download-csv")
def download_csv():
    csv_path = "output/starlink_usage.csv"
    if os.path.exists(csv_path):
        return send_file(csv_path, as_attachment=True)
    return "CSV not found. Run a scrape first.", 404

if __name__ == "__main__":
    app.run(debug=True, port=5050)
