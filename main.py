import subprocess
import sys
import time
import os
import requests
import webbrowser
from agents.triage_agent import detect_intrusion, log_to_csv, send_alert

N8N_URL = "http://localhost:5678"

def check_n8n_running():
    """Check if n8n is already running"""
    try:
        requests.get(N8N_URL, timeout=3)
        return True
    except:
        return False

def start_n8n():
    """Start n8n in background automatically"""
    print("🚀 Starting n8n in background...")
    if os.name == 'nt':  # Windows
        subprocess.Popen(
            ["n8n", "start"],
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )
    else:  # Mac/Linux
        subprocess.Popen(
            ["n8n", "start"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    print("⏳ Waiting for n8n to be ready", end="")
    for i in range(30):
        time.sleep(2)
        print(".", end="", flush=True)
        if check_n8n_running():
            print("\n✅ n8n is ready!")
            return True
    print("\n❌ n8n took too long to start.")
    return False

def main():
    print("=" * 50)
    print("  🛡️  SENTINEL AI — AUTO RUN")
    print("=" * 50)

    # Step 1: Check n8n
    print("\n[1/4] Checking n8n status...")
    if check_n8n_running():
        print("✅ n8n is already running on port 5678")
    else:
        print("⚠️  n8n not running. Starting automatically...")
        if not start_n8n():
            print("❌ Could not start n8n. Run 'n8n start' manually.")
            sys.exit(1)

    # Step 2: Open browser
    print("\n[2/4] Opening n8n in browser...")
    webbrowser.open(N8N_URL)
    time.sleep(2)

    # Step 3: Detect intrusion
    print("\n[3/4] Running triage agent...")
    time.sleep(1)
    event = detect_intrusion()
    print(f"  ⚠️  Threat : {event['attack_type']}")
    print(f"  📍 IP     : {event['source_ip']}")
    print(f"  🔴 Level  : {event['severity']}")
    print(f"  🎯 Score  : {event['confidence']}")

    # Step 4: Log + Send
    print("\n[4/4] Logging and sending alert...")
    log_to_csv(event)
    response = send_alert(event)

    print("\n" + "=" * 50)
    if response and response.status_code == 200:
        print("  ✅ SENTINEL AI EXECUTION COMPLETED")
        print("  📬 Alert sent to n8n successfully!")
        print("  👉 Check your browser — n8n workflow ran!")
    else:
        print("  ⚠️  Alert could not reach n8n webhook.")
        print("  👉 Open http://localhost:5678")
        print("  👉 Sentinel workflow → click Publish → re-run")
    print("=" * 50)

if __name__ == "__main__":
    main()
