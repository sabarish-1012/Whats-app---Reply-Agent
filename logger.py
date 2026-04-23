# logger.py - Logs every interaction + calculates performance score

import csv
import os
from datetime import datetime

LOG_FILE = "agent_log.csv"

def log_interaction(user_msg: str, intent: str, reply: str, response_time: float):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "user_message", "intent", "reply", "response_time_sec"])
        writer.writerow([
            datetime.now().isoformat(),
            user_msg,
            intent,
            reply[:100],  # truncate for log
            round(response_time, 2)
        ])

def calculate_score() -> dict:
    """
    Performance score (1-10,000 scale):
    - Speed score: faster = higher (max 4000 pts)
    - Intent accuracy score: non-general = higher (max 3000 pts)
    - Reply quality: length check (max 3000 pts)
    Total = sum of above (max 10,000)
    """
    if not os.path.isfile(LOG_FILE):
        return {"score": 0, "breakdown": {}}

    rows = []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        return {"score": 0, "breakdown": {}}

    avg_time = sum(float(r["response_time_sec"]) for r in rows) / len(rows)
    intent_hits = sum(1 for r in rows if r["intent"] != "general")
    avg_reply_len = sum(len(r["reply"]) for r in rows) / len(rows)

    # Speed: <2s = 4000, <4s = 2000, else = 500
    speed_score = 4000 if avg_time < 2 else (2000 if avg_time < 4 else 500)
    intent_score = int((intent_hits / len(rows)) * 3000)
    quality_score = min(3000, int((avg_reply_len / 100) * 1000))

    total = speed_score + intent_score + quality_score

    return {
        "score": total,
        "breakdown": {
            "speed_score": speed_score,
            "intent_accuracy_score": intent_score,
            "reply_quality_score": quality_score,
            "total_interactions": len(rows),
            "avg_response_time_sec": round(avg_time, 2)
        }
    }