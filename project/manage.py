#!/usr/bin/env python
# """Django's command-line utility for administrative tasks."""
# import os
# import sys


# def main():
#     """Run administrative tasks."""
#     os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
#     try:
#         from django.core.management import execute_from_command_line
#     except ImportError as exc:
#         raise ImportError(
#             "Couldn't import Django. Are you sure it's installed and "
#             "available on your PYTHONPATH environment variable? Did you "
#             "forget to activate a virtual environment?"
#         ) from exc
#     execute_from_command_line(sys.argv)


# if __name__ == '__main__':
#     main()


from   flask    import Flask, request, jsonify
from datetime import datetime
import random
import smtplib

app = Flask(__name__)

# In-memory data storage
water_data = []
health_reports = []

# Thresholds
PH_MIN = 6.5
PH_MAX = 8.5
TURBIDITY_MAX = 5.0
SYMPTOM_ALERT_THRESHOLD = 5

# Simulate sensor data
def generate_sensor_data():
    return {
        "timestamp": datetime.now().isoformat(),
        "pH": round(random.uniform(5.0, 9.0), 2),
        "turbidity": round(random.uniform(1.0, 10.0), 2),
        "contamination_level": round(random.uniform(0, 100), 2)
    }

@app.route('/sensor', methods=['POST'])
def add_sensor_data():
    data = request.get_json()
    water_data.append(data)
    alert = check_water_alert(data)
    return jsonify({"status": "Data added", "alert": alert})

@app.route('/report', methods=['POST'])
def add_health_report():
    data = request.get_json()
    data["timestamp"] = datetime.now().isoformat()
    health_reports.append(data)
    alert = check_health_alert()
    return jsonify({"status": "Report added", "alert": alert})

@app.route('/simulate', methods=['GET'])
def simulate_data():
    data = generate_sensor_data()
    water_data.append(data)
    alert = check_water_alert(data)
    return jsonify({"data": data, "alert": alert})

def check_water_alert(data):
    alerts = []
    if data["pH"] < PH_MIN or data["pH"] > PH_MAX:
        alerts.append("pH level out of safe range!")
    if data["turbidity"] > TURBIDITY_MAX:
        alerts.append("Water turbidity is too high!")
    if data["contamination_level"] > 80:
        alerts.append("Water contamination is severe!")
    return alerts

def check_health_alert():
    diarrhea_count = sum(1 for r in health_reports if 'diarrhea' in r["symptoms"])
    if diarrhea_count >= SYMPTOM_ALERT_THRESHOLD:
        send_alert("High number of diarrhea cases reported!")
        return ["High number of diarrhea cases reported!"]
    return []

def send_alert(message):
    print("ALERT:", message)
    # Example: send email or SMS here
    # send_email("alert@example.com", message)

def send_email(to_email, message):
    # Example email sending logic (configure properly before use)
    smtp_server = 'smtp.example.com'
    port = 587
    from_email = 'monitor@example.com'
    password = 'password'
    subject = "Water Health Alert"
    body = f"Subject:{subject}\n\n{message}"

    with smtplib.SMTP(smtp_server, port) as server:
        server.starttls()
        server.login(from_email, password)
        server.sendmail(from_email, to_email, body)

if __name__ == '__main__':
    app.run(debug=True)
