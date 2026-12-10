\# Brute force on a single account (T1110.001)



\*\*Behavior:\*\* Many failed logins against one account from one IP in a short time, which suggests password guessing.



\*\*Data source:\*\* App login events (JSONL: ts, event, user, src\_ip, outcome).



\*\*Logic and thresholds:\*\* 10 failures for the same (user, IP) within 5 minutes. 10 is well above a normal typo streak (the normal log never has more than one failure in a row), and 5 minutes is short enough to catch automated guessing.



\*\*Known false positives:\*\* A user with a stuck saved password in a browser or mobile app, or several users behind a shared office IP sharing one test account.



\*\*Analyst next steps:\*\*

1\. Check whether any success follows the failures for that user.

2\. Look up the source IP's other activity across users.

3\. If a success followed, treat as possible takeover, lock the account and force a password reset.

