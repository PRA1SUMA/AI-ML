#numpy example

import numpy as np

arr = np.array([10, 20, 30, 40])
print("Array:", arr)
print("Mean:", np.mean(arr))
print("Sum:", np.sum(arr))

import pandas as pd

data = { 
    "Name": ["Smriti", "Nikita", "Priyanka", "Prasuma"],
    "Marks": [80, 70, 90, 100]
}

df = pd.DataFrame(data)
print(df)
print("\nDescription:\n", df.describe())

#Matplotlib Example
import matplotlib.pyplot as plt

marks = [80, 70, 90, 85, 60]
plt.plot(marks)
plt.title("Student marks trend")
plt.xlabel("Student index")
plt.ylabel("Marks")
plt.slow()

