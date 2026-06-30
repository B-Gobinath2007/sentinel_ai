import requests
import json
import time
import csv
import os
from datetime import datetime

# ─────────────────────────────────────────────────────────────
# IMPORTANT: Use /webhook/ (production) NOT /webhook-test/
#   - /webhook-test/  → only works while workflow editor is OPEN
#   - /webhook/       → works always, counts as prod execution
# ─────────────────────────────────────────────────────────────
WEBHOOK_URL = "http://localhost:5678/webhook/sentinel-response"

# CSV log file path
LOG_FILE = os.path.join(os.path.dirname(__file__), '..', 'logs', 'alerts_log.csv')


def detect_intrusion():
    """Simulated intrusion event"""
    event = {
        "timestamp": datetime.now().isoformat(),
        "source_ip": "192.168.1.45",
        "attack_type": "Port Scanning",
        "severity": "HIGH",
        "confidence": 0.92,
        "status": "Threat Detected"
    }
    return event


def log_to_csv(event: dict):
    """Log alert event to CSV file for auditability"""
    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, mode='a', newline='') as csvfile:
        fieldnames = ['timestamp', 'source_ip', 'threat_type', 'severity', 'confidence']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        # Write header only if file is new
        if not file_exists:
            writer.writeheader()

        writer.writerow({
            'timestamp': event.get('timestamp'),
            'source_ip': event.get('source_ip'),
            'threat_type': event.get('attack_type'),
            'severity': event.get('severity'),
            'confidence': event.get('confidence'),
        })

    print(f"📄 Alert logged to CSV: {LOG_FILE}")


def send_alert(data: dict):
    """Send alert to n8n webhook for automated processing"""
    try:
        response = requests.post(WEBHOOK_URL, json=data, timeout=10)
        if response.status_code == 200:
            print(f"✅ Alert sent to n8n | Status: {response.status_code}")
        else:
            print(f"⚠️  n8n responded with status: {response.status_code}")
            print(f"    Response: {response.text}")
            print()
            print("    🔧 FIX: In n8n, make sure your workflow is PUBLISHED:")
            print("    → Open the Sentinel workflow")
            print("    → Click the 'Publish' button (top right)")
            print("    → Then re-run main.py")
        return response
    except requests.exceptions.ConnectionError:
        print("❌ Could not reach n8n at:", WEBHOOK_URL)
        print("   Make sure n8n is running: run 'n8n start' in a terminal")
        return None
    except requests.exceptions.Timeout:
        print("❌ n8n webhook timed out after 10 seconds.")
        return None


if __name__ == "__main__":
    print("🔍 Sentinel AI Agent Started...")
    time.sleep(2)

    intrusion = detect_intrusion()
    log_to_csv(intrusion)
    send_alert(intrusion)
