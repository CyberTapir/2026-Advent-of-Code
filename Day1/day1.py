import pandas as pd
import os

# Load file

with open("day1.txt", "r", encoding="utf-8") as file:
    # Input values into array
    numbers = [int(line.strip()) for line in file]

# Sort array of integers in ascending order
n = pd.Series(numbers)

# multiply the three values together and return the result
print(n.value_counts().head(3).index[0] * n.value_counts().head(3).index[1] * n.value_counts().head(3).index[2])
print(n.value_counts().tail(3).index[0] * n.value_counts().tail(3).index[1] * n.value_counts().tail(3).index[2])
