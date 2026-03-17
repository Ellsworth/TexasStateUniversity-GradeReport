import pandas as pd

df = pd.read_csv("data/combined_semesters.csv")

# Filter for classes that use standard letter grades (A+ through F)
letter_grades = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "D-", "F"]
df = df[df[letter_grades].sum(axis=1) > 0].copy()

grade_cols = letter_grades + ["CR", "I", "NC", "W", "P"]

df["total_students"] = df[grade_cols].sum(axis=1)

pass_cols = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-"]
df["pass_rate"] = df[pass_cols].sum(axis=1) / df["total_students"]

print(df[["Subject", "Catalog Nbr", "Section", "pass_rate"]].head())
print("\nPass Rate Stats:")
print(df["pass_rate"].describe())

print("\n10 Worst Pass Rates:")
worst_10 = df.sort_values("pass_rate").head(10)
print(worst_10[["Subject", "Catalog Nbr", "Section", "Instructor 1", "pass_rate"]])