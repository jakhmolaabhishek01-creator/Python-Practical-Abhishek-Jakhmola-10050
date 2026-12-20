# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

def main():
    names = ["Aarav","Meera","Kabir","Isha","Rohan","Diya","Vivaan","Anaya","Arjun","Sara",
             "Neil","Tara","Dev","Maya","Aditya","Kiara","Reyansh","Aditi","Ishaan","Sana",
             "Yash","Nisha"]
    scores = [
        [88,91,79,85,90],[76,82,80,74,78],[95,89,92,94,96],[67,72,70,65,69],
        [42,55,48,51,46],[35,44,39,41,38],[95,97,93,91,98],[81,84,79,86,80],
        [58,61,64,59,62],[73,75,71,77,74],[64,68,66,63,65],[89,86,91,88,90],
        [52,57,54,56,59],[92,90,94,93,91],[78,76,80,82,79],[69,71,68,73,70],
        [84,88,86,82,85],[47,49,45,52,50],[61,65,63,67,62],[96,94,98,95,97],
        [55,58,60,57,56],[87,83,85,89,86]
    ]
    subjects = ["Python", "Maths", "DBMS", "English", "Statistics"]
    df = pd.DataFrame(scores, columns=subjects)
    df.insert(0, "Student", names)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df[subjects].mean(axis=1)
    df["Grade"] = df["Percentage"].apply(grade)
    df.to_csv(BASE / "student_performance.csv", index=False)

    averages = df[subjects].mean()
    plt.figure(figsize=(9, 5))
    bars = plt.bar(subjects, averages, label="Average marks")
    plt.bar_label(bars, fmt="%.1f", padding=3)
    plt.title("Average Marks by Subject")
    plt.ylabel("Average marks out of 100")
    plt.ylim(0, 110)
    plt.grid(axis="y", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(BASE / "subject_average_bar.png", dpi=300)
    plt.close()

    distribution = df["Grade"].value_counts().reindex(["A","B","C","D","F"], fill_value=0)
    plt.figure(figsize=(7, 6))
    explode = [0.10 if count == distribution.max() and count > 0 else 0 for count in distribution]
    plt.pie(distribution, labels=distribution.index, autopct="%1.1f%%", startangle=90,
            explode=explode, shadow=False)
    plt.title("Grade Distribution")
    plt.legend(title="Grade")
    plt.tight_layout()
    plt.savefig(BASE / "grade_distribution_pie.png", dpi=300)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Student percentages")
    plt.title("Distribution of Overall Percentages")
    plt.xlabel("Percentage")
    plt.ylabel("Number of students")
    plt.grid(axis="y", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(BASE / "percentage_histogram.png", dpi=300)
    plt.close()

    print(df.to_string(index=False))
    print("\\nSubject averages:\\n", averages.round(2))
    print("\\nSaved three 300-DPI chart images and student_performance.csv")

if __name__ == "__main__":
    main()
