# 🛡️ Sentinel AI

An AI-powered intrusion detection and alert system that uses a modular triage-based approach to detect, log, and respond to cybersecurity threats in real time.

---

## 🚨 Problem Statement

Modern networks face a barrage of intrusion attempts — port scans, brute-force attacks, and lateral movement. Manual monitoring is slow and error-prone. Sentinel AI automates threat detection and response using AI agents and workflow automation.

---

## 💡 Proposed Solution

Sentinel AI follows a **modular triage-based approach**:

- Simulates intrusion events
- Logs alerts into a CSV file for auditability
- Sends real-time alerts to n8n for automated processing

---

## 🔄 System Flow

```
main.py → Triage Agent → CSV Logs → n8n Webhook
```

---

## ⚙️ Technologies Used

- Python 3
- n8n (workflow automation)
- CSV logging
- Git & GitHub

---

## 📁 Project Structure

```
sentinel-ai/
├── main.py
├── agents/
│   └── triage_agent.py
├── logs/
│   └── alerts_log.csv
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/sentinel-ai.git
cd sentinel-ai
```

### 2. Install Dependencies

```bash
pip install requests
```

### 3. Configure the Webhook

Open `agents/triage_agent.py` and update the webhook URL:

```python
WEBHOOK_URL = "http://localhost:5678/webhook-test/sentinel-response"
```

### 4. Run the System

```bash
python main.py
```

---

## 📊 CSV Log Format

Alerts are saved to `logs/alerts_log.csv` with the following columns:

| Column       | Description                        |
|--------------|------------------------------------|
| timestamp    | ISO format datetime of the alert   |
| source_ip    | IP address of the threat source    |
| threat_type  | Type of attack detected            |
| severity     | HIGH / MEDIUM / LOW                |
| confidence   | AI confidence score (0.0 - 1.0)    |

---

## 🔗 n8n Integration

1. Start n8n locally: `npx n8n`
2. Create a new workflow with a **Webhook** trigger node
3. Set the path to `/webhook-test/sentinel-response`
4. Add downstream nodes (Email, Slack, database, etc.)
5. Run `main.py` to fire the alert

---

## 🛠️ Future Improvements

- Real-time network packet analysis
- Machine learning-based anomaly detection
- Slack / email notification integration
- Dashboard UI for alert visualization
- Multi-agent orchestration

---

## 👤 Author

Built with ❤️ by **Sivani**

---

## 📄 License

MIT License — free to use, modify, and distribute.
