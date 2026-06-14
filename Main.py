import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
df=pd.read_csv("Penguins_Data.csv")
print(df.head())
print(df.columns)
print(df.isnull().sum())
print(df.hist(figsize=(15,15),bins=25,grid=False))
plt.tight_layout() # Prevent overlap
plt.show()
sns.barplot(data=df, x="Culmen Depth (mm)", y="Flipper Length (mm)")
plt.show()
corr_matrix = df.select_dtypes(include=['number']).corr()
plt.figure(figsize=(20,10))
sns.heatmap(corr_matrix,annot=True)
plt.show()
sns.countplot(x='Culmen Depth (mm)', data=df)
plt.show()