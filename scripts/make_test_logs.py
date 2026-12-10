import json
import random
from datetime import datetime, timedelta, timezone

random.seed(7)
START = datetime(2026, 12, 8, 10, 0, 0, tzinfo=timezone.utc)
USERS = ["alice", "bob", "carol", "dave", "erin", "frank"]

def ev(ts, event, user, ip, outcome=None):
    d = {"ts": ts.isoformat(), "event": event, "user": user, "src_ip": ip}
    if outcome:
        d["outcome"] = outcome
    return d

def write(path, events):
    events.sort(key=lambda e: e["ts"])
    with open(path, "w") as f:
        for e in events:
            f.write(json.dumps(e) + "\n")

# Normal day: each user logs in a few times and rarely mistypes a password
normal = []
for i, u in enumerate(USERS):
    ip = f"198.51.100.{10 + i}"
    for _ in range(5):
        t = START + timedelta(minutes=random.randint(0, 480))
        if random.random() < 0.2:
            normal.append(ev(t, "login", u, ip, "failure"))
            t += timedelta(seconds=20)
        normal.append(ev(t, "login", u, ip, "success"))
write("tests/app_normal.jsonl", normal)

# Attack log: brute force on one user plus spraying from another IP
attack = list(normal)
t = START + timedelta(hours=9)
for k in range(12):   # brute force: 12 failures, one user, one IP
    attack.append(ev(t + timedelta(seconds=5 * k), "login", "bob", "203.0.113.5", "failure"))
t2 = START + timedelta(hours=10)
for k, u in enumerate(USERS):   # spraying: many users, one IP
    attack.append(ev(t2 + timedelta(seconds=5 * k), "login", u, "203.0.113.9", "failure"))
write("tests/app_attack.jsonl", attack)

# Takeover log: spraying, then one success
takeover = list(normal)
t3 = START + timedelta(hours=11)
for k, u in enumerate(USERS[1:]):
    takeover.append(ev(t3 + timedelta(seconds=5 * k), "login", u, "203.0.113.20", "failure"))
takeover.append(ev(t3 + timedelta(seconds=40), "login", "alice", "203.0.113.20", "success"))
write("tests/app_takeover.jsonl", takeover)