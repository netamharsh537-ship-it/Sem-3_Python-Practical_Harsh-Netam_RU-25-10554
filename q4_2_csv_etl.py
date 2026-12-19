# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict
from xml.dom import minidom

BASE = os.path.dirname(os.path.abspath(__file__))
path = lambda name: os.path.join(BASE, name)

RECORDS = [
    (1, "Aarav", "CSE", 88, "Pass"), (2, "Diya", "ECE", 92, "Pass"),
    (3, "Kabir", "CSE", 45, "Fail"), (4, "Isha", "ME", 76, "Pass"),
    (5, "Rohan", "ECE", 67, "Pass"), (6, "Zoya", "ME", 38, "Fail"),
    (7, "Arjun", "CSE", 81, "Pass"), (8, "Neha", "CE", 59, "Pass"),
    (9, "Vivaan", "CE", 72, "Pass"), (10, "Tanya", "ECE", 95, "Pass"),
    (11, "Manav", "ME", 54, "Pass"), (12, "Sara", "CSE", 33, "Fail"),
]
THRESHOLD = 60


def create_csv():
    with open(path("students.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv():
    with open(path("students.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def summarize(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2), "min": min(scores), "max": max(scores),
        "count": len(scores),
        "count_per_branch": {b: len(v) for b, v in groups.items()},
        "mean_per_branch": {b: round(sum(v) / len(v), 2) for b, v in groups.items()},
    }


def write_json(rows, summary):
    with open(path("students_clean.json"), "w") as f:
        json.dump({"summary": summary, "records": rows}, f, indent=4)


def write_xml(rows):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    pretty = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    with open(path("students_clean.xml"), "w") as f:
        f.write(pretty)


def write_html(rows, summary):
    head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
    body = "".join(
        "<tr>" + "".join(f"<td>{r[k]}</td>" for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>"
        for r in rows
    )
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:30px}}
table{{border-collapse:collapse;width:60%}}
th{{background:#2c3e50;color:#fff;padding:8px}}
td{{border:1px solid #ccc;padding:8px;text-align:center}}
tr:nth-child(even){{background:#f2f2f2}}
</style></head><body>
<h2>Students scoring &ge; {THRESHOLD}</h2>
<p>Overall mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']} | Records: {summary['count']}</p>
<table><tr>{head}</tr>{body}</table></body></html>"""
    with open(path("students_report.html"), "w") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    summary = summarize(rows)
    print("Summary:", json.dumps(summary, indent=2))
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(rows)} records meet threshold >= {THRESHOLD}")
    write_json(filtered, summary)
    write_xml(filtered)
    write_html(filtered, summary)
    print("Files written: students.csv, students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()
