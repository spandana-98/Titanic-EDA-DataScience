import pandas as pd

# STEP 1: LOAD DATASET
df = pd.read_csv("Titanic.csv")

print("\n========== TITANIC EDA ANALYSIS ==========")

# STEP 2: FIRST FIVE ROWS
print("\n1. FIRST FIVE ROWS")
print(df.head())

# STEP 3: DATASET INFORMATION
print("\n2. DATASET INFORMATION")
df.info()

# STEP 4: STATISTICAL SUMMARY
print("\n3. STATISTICAL SUMMARY")
print(df.describe())

# STEP 5: MISSING VALUES
print("\n4. MISSING VALUES")
print(df.isnull().sum())

# STEP 6: HANDLE MISSING VALUES
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])

df = df.drop(columns=["deck"])

print("\n5. MISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# STEP 7: REMOVE DUPLICATES
print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

df = df.drop_duplicates()
print("Dataset shape:", df.shape)

# STEP 8: SURVIVAL RATE BY GENDER
print("\n7. SURVIVAL RATE BY GENDER")
print(df.groupby("sex")["survived"].mean() * 100)

# STEP 9: SURVIVAL RATE BY CLASS
print("\n8. SURVIVAL RATE BY PASSENGER CLASS")
print(df.groupby("pclass")["survived"].mean() * 100)

# STEP 10: AVERAGE AGE BY GENDER
print("\n9. AVERAGE AGE BY GENDER")
print(df.groupby("sex")["age"].mean())

# STEP 11: SAVE CLEANED DATASET
df.to_csv("Titanic_Cleaned.csv", index=False)

print("\n10. CLEANED DATASET SAVED SUCCESSFULLY!")
print("\n========== EDA COMPLETED ==========")
