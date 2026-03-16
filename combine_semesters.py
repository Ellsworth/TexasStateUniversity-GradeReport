import pandas as pd

semesters = {
    "Spring 2025": "data/Spring 2025.csv",
    "Fall 2025": "data/Fall 2025.csv",
}

combined_data = []
for semester, file_path in semesters.items():
    df = pd.read_csv(file_path)
    df["Semester"] = semester
    combined_data.append(df)

combined_df = pd.concat(combined_data, ignore_index=True)
combined_df.to_csv("data/combined_semesters.csv", index=False)