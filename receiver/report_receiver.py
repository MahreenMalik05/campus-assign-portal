from flask import Flask, request, jsonify
import json
from pathlib import Path
from datetime import datetime, timezone

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1_000_000

REPORT_FILE = Path(__file__).resolve().parent / "test-report.json"


@app.route("/", methods=["GET"])
def home():
    return "Report Receiver is Running"


@app.route("/report", methods=["POST"])
def receive_report():

    report = request.get_json(silent=True)

    if not isinstance(report, dict):
        return jsonify({"error": "Invalid JSON report"}), 400

    report["received_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    REPORT_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("Report received successfully!")
    print(f"Report saved to: {REPORT_FILE}")

    return jsonify({
        "message": "Report saved successfully"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)