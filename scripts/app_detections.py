import json
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta

WINDOW = timedelta(minutes=5)
BRUTE_FAILS = 10       # failures for one user from one IP
SPRAY_USERS = 5        # distinct users failed from one IP

def load(path):
    events = []
    with open(path) as f:
        for line in f:
            e = json.loads(line)
            e["ts"] = datetime.fromisoformat(e["ts"])
            events.append(e)
    return sorted(events, key=lambda e: e["ts"])

def sliding(events, key_fn, test):
    buckets = defaultdict(deque)
    alerts = []
    for e in events:
        k = key_fn(e)
        q = buckets[k]
        q.append(e)
        while q and e["ts"] - q[0]["ts"] > WINDOW:
            q.popleft()
        if test(q):
            alerts.append((k, e["ts"].isoformat(), len(q)))
            q.clear()  # avoid duplicate alerts for the same burst
    return alerts

def failures(events):
    return [e for e in events
            if e["event"] == "login" and e.get("outcome") == "failure"]

def brute_force(events):
    return sliding(failures(events),
                   lambda e: (e["user"], e["src_ip"]),
                   lambda q: len(q) >= BRUTE_FAILS)

def spraying(events):
    return sliding(failures(events),
                   lambda e: e["src_ip"],
                   lambda q: len({x["user"] for x in q}) >= SPRAY_USERS)

if __name__ == "__main__":
    ev = load(sys.argv[1])
    print("brute_force:", brute_force(ev))
    print("spraying:", spraying(ev))