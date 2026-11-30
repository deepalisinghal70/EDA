# Credit Risk Analysis using Python

## Project Overview
This project explores a Credit Risk dataset to understand the factors associated with loan defaults. The analysis focuses on identifying patterns in borrowers' financial details, employment information, loan characteristics, and previous credit history.

The main objective is to understand **what makes some borrowers more likely to default on their loans** through Exploratory Data Analysis (EDA).

## Problem Statement
Lending institutions need to evaluate borrowers before approving loans. Factors such as annual income, employment length, loan amount, loan purpose, and credit history can help assess a borrower's repayment ability.

This project analyses these factors to identify patterns and understand their relationship with loan defaults.

## Dataset Information
- **Dataset:** Credit Risk Dataset
- **Total Records:** 32,581
- **Total Features:** 12
- **Analysis Type:** Exploratory Data Analysis (EDA)

### Dataset Features

| Feature | Description |
|---|---|
| `person_age` | Age of the borrower |
| `person_income` | Annual income of the borrower |
| `person_home_ownership` | Home ownership status |
| `person_emp_length` | Employment length in years |
| `loan_intent` | Purpose of the loan |
| `loan_grade` | Loan grade assigned to the borrower |
| `loan_status` | Indicates whether the borrower defaulted (1) or not (0) |
| `loan_int_rate` | Interest rate of the loan |
| `loan_percent_income` | Loan amount as a percentage of annual income |
| `loan_amnt` | Amount of loan taken |
| `cb_person_default_on_file` | Previous default history |
| `cb_person_cred_hist_length` | Length of the borrower's credit history |

## Tools and Libraries
- Python
- Pandas – Data handling and analysis
- Matplotlib – Data visualization
- Seaborn – Statistical data visualization

## Project Workflow
1. **Data Understanding:** Explored the dataset using `head()`, `tail()`, `info()`, `describe()`, and `shape`.
2. **Data Cleaning:** Checked for missing values, duplicates, and unusual entries.
3. **Data Preprocessing:** Handled data quality issues and prepared the dataset for analysis.
4. **Exploratory Data Analysis:** Examined relationships between borrower details, loan characteristics, and default status.
5. **Data Visualization:** Used charts and plots to understand patterns in the dataset.
6. **Insights and Conclusions:** Summarized the key findings and possible implications for lending decisions.

## Key Questions Explored
- Which loan purpose has the highest default rate?
- What are the largest loan amounts among borrowers who defaulted?
- What is the average annual income of borrowers who defaulted?
- How many borrowers have a previous default history?
- Which loan grade has the highest average interest rate?

## Key Findings
- Debt Consolidation has the highest default rate among the loan purposes analysed.
- The analysis identified the 10 largest loan records among borrowers who defaulted.
- The average annual income of borrowers who defaulted was approximately Rs. 49,126.
- A total of 5,745 borrowers had a previous default history.
- Loan Grade G had the highest average interest rate.

## Limitations
The dataset contains missing values in some columns, including employment length and loan interest rate. The findings show patterns and associations in the available data; they do not establish that any particular factor directly causes loan defaults.

## Conclusion
This project helped explore how financial and loan-related factors are associated with credit risk. It highlights why lenders may need to consider multiple factors, including income, loan purpose, loan grade, and previous repayment history, when evaluating borrowers.

## Future Scope
- Explore more relationships between borrower characteristics and loan defaults.
- Perform deeper statistical analysis of default patterns.
- Develop a predictive machine learning model to estimate the likelihood of loan default.

---

*This project was completed as a Python-based Exploratory Data Analysis project to strengthen my understanding of data cleaning, analysis, and visualization.*
