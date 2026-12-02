
import numpy as np
import pandas as pd

file = open("Day 1/input.txt", "r")

data = []
for line in file:
    data.append(line.strip())
file.close()

data = np.array(data, int)
df = pd.DataFrame({"Label": data})
column_count = df.apply(pd.Series.value_counts)
print(np.prod(column_count.head(3).index))
