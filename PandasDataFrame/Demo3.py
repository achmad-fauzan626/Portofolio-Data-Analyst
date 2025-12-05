# Access Group of rows or columns by integer positions in a Pandas DataFrame
# Code by Studyipedia

import pandas as pd

# Dataset
data = {
    'Student': ["Amit", "Jhon", "Jacob", "David", "Steve"],
    'Rank': [1, 4, 3, 5, 2],
    'Marks': [95, 70, 80, 60, 90]
}

df = pd.DataFrame(data, index=['RowA', 'RowB', 'RowC', 'RowD', 'RowE'])

print("Student Records\n\n", df)

# Access using rows or columns ny integer positions

print("\nValue =\n ",df.iloc[[0,2]])