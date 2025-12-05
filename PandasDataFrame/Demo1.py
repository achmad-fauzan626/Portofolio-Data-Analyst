# Creat a Pandas DataFrame
# Code by Studiopedia

import pandas as pd

# Dataset
data = {
    'Student': ["Amit", "Jhon", "Jacob", "David", "Steve"],
    'Rank': [1, 4, 3, 5, 2],
    'Marks': [95, 70, 80, 60, 90]
}

df = pd.DataFrame(data)

print("Student Record\n\n", df)