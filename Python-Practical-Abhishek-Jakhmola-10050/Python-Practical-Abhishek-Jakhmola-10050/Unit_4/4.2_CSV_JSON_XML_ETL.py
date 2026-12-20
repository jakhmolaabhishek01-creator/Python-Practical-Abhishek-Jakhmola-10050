# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline: CSV to JSON, XML and HTML
import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from statistics import mean

BASE = Path(__file__).parent
CSV_FILE = BASE / "student_records.csv"

def create_sample_csv():
    rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        [1, "Aarav", "CSE", 88, "Pass"], [2, "Meera", "ECE", 76, "Pass"],
        [3, "Kabir", "CSE", 91, "Pass"], [4, "Isha", "IT", 67, "Pass"],
        [5, "Rohan", "ECE", 42, "Pass"], [6, "Diya", "IT", 35, "Review"],
        [7, "Vivaan", "CSE", 95, "Pass"], [8, "Anaya", "ECE", 81, "Pass"],
        [9, "Arjun", "IT", 58, "Review"], [10, "Sara", "CSE", 73, "Pass"],
        [11, "Neil", "ECE", 64, "Pass"], [12, "Tara", "IT", 89, "Pass"]
    ]
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)

def run_etl(threshold=60):
    with CSV_FILE.open(newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))
    for row in records:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
    scores = [row["Score"] for row in records]
    grouped = {}
    for row in records:
        grouped.setdefault(row["Branch"], []).append(row["Score"])
    print(f"Records: {len(records)} | Mean: {mean(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
    for branch, values in grouped.items():
        print(f"{branch}: mean={mean(values):.2f}, min={min(values)}, max={max(values)}, count={len(values)}")
    cleaned = [row for row in records if row["Score"] >= threshold]
    with (BASE / "cleaned_students.json").open("w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)
    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(BASE / "cleaned_students.xml", encoding="utf-8", xml_declaration=True)
    html_rows = "".join(
        "<tr>" + "".join(f"<td>{row[k]}</td>" for k in ["ID", "Name", "Branch", "Score", "Status"]) + "</tr>"
        for row in cleaned
    )
    html = """<!doctype html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #999;padding:8px;text-align:left}th{background:#dce8f5}</style></head>
<body><h1>Student Score Report</h1><p>Threshold: """ + str(threshold) + """</p>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>""" + html_rows + "</table></body></html>"
    (BASE / "student_report.html").write_text(html, encoding="utf-8")
    print(f"Exported {len(cleaned)} records to JSON, XML and HTML.")

if __name__ == "__main__":
    create_sample_csv()
    run_etl()
