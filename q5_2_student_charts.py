# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

rng = np.random.default_rng(42)
df = pd.DataFrame(
    rng.integers(30, 100, size=(24, 5)), columns=SUBJECTS,
    index=[f"Student_{i:02d}" for i in range(1, 25)],
)
df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 65 else "C" if p >= 50 else "D" if p >= 40 else "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[SUBJECTS].mean()
print(df.round(2).to_string())
print("\nSubject averages:\n", averages.round(2))
df.round(2).to_csv(os.path.join(BASE, "student_results.csv"))

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=plt.cm.viridis(np.linspace(0.2, 0.9, 5)), label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig(os.path.join(BASE, "bar_subject_averages.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart with exploded top slice
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.1 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grade", loc="lower right")
fig.savefig(os.path.join(BASE, "pie_grade_distribution.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#e67e22", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.savefig(os.path.join(BASE, "hist_percentages.png"), dpi=300, bbox_inches="tight")
plt.close(fig)
print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentages.png")
