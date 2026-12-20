# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
from collections import Counter
from datetime import datetime
import re
from pathlib import Path

LOG_FILE = Path(__file__).with_name("server.log")
REPORT_FILE = Path(__file__).with_name("report.txt")
AUDIT_FILE = Path(__file__).with_name("audit.txt")

def create_sample_log():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login successful", "Database connection established",
        "Disk space running low", "Request processed successfully",
        "File not found", "Backup completed successfully",
        "Invalid password attempt", "Server response delayed"
    ]
    with LOG_FILE.open("w", encoding="utf-8") as file:
        for i in range(24):
            timestamp = datetime(2026, 1, 1, 8, 0).replace(minute=i).strftime("%Y-%m-%d %H:%M:%S")
            level = levels[i % len(levels)]
            file.write(f"{timestamp} {level} {messages[i % len(messages)]}\\n")

def analyze_log():
    with LOG_FILE.open("r", encoding="utf-8") as file:
        lines = file.readlines()
    text = "".join(lines)
    counts = Counter()
    words = Counter()
    for line in lines:
        match = re.search(r"\\b(INFO|WARNING|ERROR)\\b", line)
        if match: counts[match.group(1)] += 1
        words.update(re.findall(r"\\b[A-Za-z]+\\b", line.lower()))
    report = [
        "SERVER LOG ANALYSIS REPORT",
        f"Total lines: {len(lines)}",
        f"Total words: {len(re.findall(r'\\b\\w+\\b', text))}",
        f"Total characters: {len(text)}",
        "Severity counts:"
    ]
    report.extend(f"  {level}: {counts[level]}" for level in ("INFO", "WARNING", "ERROR"))
    report.append("Top 5 frequent words:")
    report.extend(f"  {word}: {count}" for word, count in words.most_common(5))
    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\\n".join(report) + "\\n")
    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\\n")
    print("\\n".join(report))
    print("Saved report.txt and appended audit.txt")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()
