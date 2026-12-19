# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator
import datetime
import os
import re
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

SAMPLE = [
    ("INFO", "Server started on port 8080"),
    ("INFO", "User login successful for user admin"),
    ("WARNING", "High memory usage detected"),
    ("INFO", "Request received for page home"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Database connection restored"),
    ("WARNING", "Disk space running low on volume data"),
    ("INFO", "User logout successful for user admin"),
    ("ERROR", "Timeout while calling payment service"),
    ("INFO", "Request received for page about"),
    ("INFO", "Cache cleared successfully"),
    ("WARNING", "Slow response from payment service"),
    ("ERROR", "Failed to send email notification"),
    ("INFO", "User login successful for user guest"),
    ("INFO", "Request received for page contact"),
    ("WARNING", "Failed login attempt for user guest"),
    ("INFO", "Backup completed successfully"),
    ("ERROR", "Unhandled exception in request handler"),
    ("INFO", "Server health check passed"),
    ("INFO", "Request received for page home"),
    ("WARNING", "Certificate expires in 10 days"),
    ("INFO", "Scheduled job completed successfully"),
]


def create_log():
    start = datetime.datetime(2026, 1, 15, 9, 0, 0)
    with open(LOG, "w") as f:  # write mode
        for i, (level, msg) in enumerate(SAMPLE):
            ts = start + datetime.timedelta(minutes=7 * i)
            f.write(f"{ts:%Y-%m-%d %H:%M:%S} {level} {msg}\n")


def analyze():
    lines = words = chars = 0
    levels = Counter()
    freq = Counter()
    with open(LOG, "r") as f:  # read mode
        for line in f:
            lines += 1
            chars += len(line)
            parts = line.split()
            words += len(parts)
            if len(parts) > 2:
                levels[parts[2]] += 1
                for w in parts[3:]:
                    freq[re.sub(r"\W", "", w.lower())] += 1
    return lines, words, chars, levels, freq.most_common(5)


def main():
    create_log()
    lines, words, chars, levels, top5 = analyze()
    with open(REPORT, "w") as r:
        r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
        r.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
        r.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            r.write(f"  {lvl:<8}: {levels[lvl]}\n")
        r.write("\nTop 5 most frequent words (message text):\n")
        for rank, (w, c) in enumerate(top5, 1):
            r.write(f"  {rank}. {w:<12} {c}\n")
    with open(AUDIT, "a") as a:  # append mode
        a.write(f"Analysis executed at {datetime.datetime.now():%Y-%m-%d %H:%M:%S}\n")
    with open(REPORT) as r:
        print(r.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
