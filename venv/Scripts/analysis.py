import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# URL for the Titanic dataset
# url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

# Load the data
df = pd.read_csv('venv/data/titanic.csv')

# Display first few rows
print(df.head())
# Shape of the dataset
print("Shape:", df.shape)

# Data types and non‑null counts
print(df.info())

# Basic statistics for numeric columns
print(df.describe())
# Missing values per column
print(df.isnull().sum())
# Look at unique values in 'Sex' and 'Embarked'
print(df['Sex'].value_counts())
print(df['Embarked'].value_counts())
# Drop Cabin column
df_clean = df.drop('Cabin', axis=1)

# Fill missing Age with median
median_age = df_clean['Age'].median()
df_clean['Age'] = df_clean['Age'].fillna(median_age)

# Fill missing Embarked with mode (most frequent)
mode_embarked = df_clean['Embarked'].mode()[0]
df_clean['Embarked'] = df_clean['Embarked'].fillna(mode_embarked)

# Verify no missing values remain
print(df_clean.isnull().sum())

# Group by Sex and compute survival mean (1 = survived)
survival_by_sex = df_clean.groupby('Sex')['Survived'].mean()
print(survival_by_sex)

survival_by_class = df_clean.groupby('Pclass')['Survived'].mean()
print(survival_by_class)

plt.figure(figsize=(10, 6))
sns.histplot(data=df_clean, x='Age', hue='Survived', bins=30, kde=True)
plt.title('Age Distribution by Survival')
plt.xlabel('Age')
plt.ylabel('Count')
plt.savefig('images/age_survival.png')
plt.show()

numeric_cols = ['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare']
corr = df_clean[numeric_cols].corr()
print(corr)

# Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix')
plt.savefig('images/correlation.png')
plt.show()

df_clean.to_csv('venv/data/titanic_clean.csv', index=False)