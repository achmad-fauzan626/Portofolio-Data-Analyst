# Iterate a Pandas DataFrame to display the column names
# Code by Studyipedia

import pandas as pd

# Dataset
data = {
    'Student': ["Amit", "Jhon", "Jacob", "David", "Steve"],
    'Rank': [1, 4, 3, 5, 2],
    'Marks': [95, 70, 80, 60, 90]
}

df = pd.DataFrame(data, index=['Student1', 'Student2', 'Student3', 'Student4', 'Student5'])

# Use the indexes argument to sent your indexes

print("Student Records\n\n", df)

# Iterating
print("\nDisplaying the Columns:")
for col in df:
    print(col)