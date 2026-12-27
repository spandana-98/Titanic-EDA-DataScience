# Titanic Dataset – Exploratory Data Analysis (EDA)

## Project Overview
This project performs Exploratory Data Analysis (EDA) on the Titanic dataset using Python and Pandas.

The main objective is to understand passenger information, identify missing values, clean the dataset, and analyze survival patterns based on gender and passenger class.

## Objectives
- Load and explore the Titanic dataset.
- Display the first five records.
- Understand dataset structure and statistical information.
- Identify and handle missing values.
- Remove duplicate records.
- Analyze survival rates by gender.
- Analyze survival rates by passenger class.
- Calculate average age by gender.
- Export the cleaned dataset.

## Technologies Used
- Python
- Pandas
- VS Code

## Project Files

| File Name | Description |
|---|---|
| Titanic.csv | Original Titanic dataset |
| eda_analysis.py | Python code for EDA |
| Titanic_Cleaned.csv | Cleaned dataset after preprocessing |
| README.md | Project documentation |

## Data Cleaning
The following preprocessing operations were performed:

1. Filled missing age values using the median.
2. Filled missing embarked values using the mode.
3. Filled missing embark_town values using the mode.
4. Removed the deck column because it contained many missing values.
5. Removed duplicate records.

## Analysis Results

- Original dataset contained 891 records and 15 columns.
- 177 missing values were found in the age column.
- 688 missing values were found in the deck column.
- 116 duplicate records were removed.
- Final cleaned dataset contains 775 records and 14 columns.
- No missing values remain in the cleaned dataset.

### Survival Rate by Gender

| Gender | Survival Rate |
|---|---:|
| Female | 73.97% |
| Male | 21.53% |

### Survival Rate by Passenger Class

| Passenger Class | Survival Rate |
|---|---:|
| First Class | 63.33% |
| Second Class | 50.61% |
| Third Class | 25.94% |

### Average Age by Gender

| Gender | Average Age |
|---|---:|
| Female | 27.93 |
| Male | 30.58 |

## How to Run the Project

### Step 1: Install Pandas

```bash
pip install pandas
```

### Step 2: Run the Python file

```bash
python eda_analysis.py
```

### Step 3: Check the Output

The program displays:
- Dataset information
- Statistical summary
- Missing values
- Duplicate records
- Survival analysis results
- Average age by gender

The cleaned dataset is automatically saved as `Titanic_Cleaned.csv`.

## Conclusion

The Titanic dataset was successfully explored and cleaned using Python and Pandas.

The analysis shows that female passengers had a higher survival rate than male passengers. Passengers travelling in first class also had a higher survival rate compared to passengers in second and third class.

This project helped demonstrate practical skills in data exploration, data cleaning, data preprocessing, and data analysis using Pandas.

## Author
siddavaram spandana