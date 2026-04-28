import pandas as pd

# Load CSV file
df = pd.read_csv('student_marks.csv')

# Clean column names (remove spaces if any)
df.columns = df.columns.str.strip()

# Standardize text values (avoid mismatch issues)
df['Subject'] = df['Subject'].str.strip()
df['TestType'] = df['TestType'].str.strip().str.title()
df['Student'] = df['Student'].str.strip()

# Debug: check data
print("Original Data:")
print(df.head())
print("\nColumns:", df.columns.tolist())

# Create pivot table
pivot = pd.pivot_table(
    df,
    index='Student',
    columns=['Subject', 'TestType'],
    values='Marks',
    aggfunc='mean'
)

# Flatten MultiIndex columns
pivot.columns = ['_'.join(col) for col in pivot.columns]

# Reset index
pivot = pivot.reset_index()

# Get unique subjects
subjects = df['Subject'].unique()

# Calculate improvement (Final - Midterm)
for subj in subjects:
    final_col = f'{subj}_Final'
    midterm_col = f'{subj}_Midterm'
    improve_col = f'{subj}_Improvement'

    if final_col in pivot.columns and midterm_col in pivot.columns:
        pivot[improve_col] = (pivot[final_col] - pivot[midterm_col]).round(2)

# Final output
print("\nReshaped Student Marks with Improvement:")
print("=" * 60)
print(pivot)

# Optional: Save to Excel
pivot.to_excel('student_report.xlsx', index=False)

print("\n✅ Report saved as 'student_report.xlsx'")