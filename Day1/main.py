import numpy as np
import pandas as pd

file = open("Day1/input.txt", "r")

data = []
for line in file:
    data.append(line.strip())
file.close()


df = pd.DataFrame({"Label": np.array(data, int)})
column_count = df.apply(pd.Series.value_counts)
print(np.prod(column_count.head(3).index))
print(np.prod(column_count.tail(3).index))
