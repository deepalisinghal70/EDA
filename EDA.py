import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

df = pd.read_csv("BOOTCAMP/credit_risk_dataset.csv")
#STEP 2: READING AND INSECTION

print("First 5 Rows")
print(df.head())

print("\nLast 5 Rows")
print(df.tail()) 

print("\nSize of Dataset: ",df.shape)

print("\nStructure Of Data")
df.info() 

print("\nStatistical Info\n")
print(df.describe(include="all"))

print("\nData Type of Each Column\n")
print(df.dtypes)



#STEP 3 & 4 : CLEANING & PRE-PROCESSING

print("Number of Null Rows Before Cleaning:")
print(df.isnull().sum())

df['person_emp_length'] = df['person_emp_length'].fillna(df['person_emp_length'].median())
df['loan_int_rate'] = df['loan_int_rate'].fillna(df['loan_int_rate'].median())

print("\nNumber of Null Rows After Cleaning:")
print(df.isnull().sum())

print("\nNo. of Duplicate Rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Size after dropping duplicates:", df.shape)

print("\nUnusual Values with Age greater than 100 or less than 18")
print(df[(df['person_age'] < 18) | (df['person_age'] > 100)][['person_age', 'person_income', 'person_emp_length']])
df=df.loc[df['person_age']<=100]

df.to_csv('cleaned_credit_risk.csv', index=False) 



#STEP 5: ANALYZE

print("1. Which loan purpose has the highest default rate?\n",df.groupby('loan_intent')['loan_status'].mean().idxmax())
print("\n2. Which are the 10 largest loans among borrowers who defaulted?\n",df[df['loan_status'] == 1].nlargest(10, 'loan_amnt'))
print("\n3. What is the average income of borrowers who defaulted?\n", df[df['loan_status'] == 1]['person_income'].mean())
print("\n4. How many borrowers have a previous default history?\n",df['cb_person_default_on_file'].value_counts()['Y'])
print("\n5. Which loan grade has the highest average interest rate?")
interest = df.groupby('loan_grade')['loan_int_rate'].mean()
print(interest.idxmax())



#STEP 6: VISUALIZATION

#1. LOAN STATUS- BAR GRAPH

plt.figure(figsize=(10,6))
sns.countplot(data=df, x='loan_status')
plt.title('Distribution of Loan Status')
plt.xlabel('0- No Ongoing Loans, 1-Ongoing Loans')
plt.ylabel('Number of Borrowers')
plt.tight_layout()
plt.show()


#2. INCOME- HISTOGRAM

plt.figure(figsize=(10,6))
sns.histplot(data=df,x='person_income', bins=70, kde=True)
plt.title('Distribution of Income')
plt.xlabel('Annual Income')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()


#3. LOAN AMOUNT VS LOAN STATUS- BOX PLOT

plt.figure(figsize=(10,6))
sns.boxplot(data=df,x='loan_status',y='loan_amnt')
plt.title('Loan Amount Distribution by Loan Status')
plt.xlabel('0=No Ongoing Loan, 1=Ongoing Loan')
plt.ylabel('Loan Amount')
plt.tight_layout()
plt.show()


#4. RATE BY LOAN INTENT- BAR PLOT

loan_counts=df['loan_intent'].value_counts()
plt.figure(figsize=(10,6))
plt.pie(loan_counts,labels=loan_counts.index,autopct='%1.1f%%')
plt.title('Distribution of Loans by Purpose')
plt.tight_layout()
plt.show()


#5. INCOME VS LOAN AMT- SCATTER PLOT

plt.figure(figsize=(10,6))
sns.scatterplot(data=df,x='person_income', y='loan_amnt',hue='loan_status',alpha=0.5)
plt.title('Relation between Income and Loan')
plt.xlabel('Annual Income')
plt.ylabel('Loan Amount')
plt.tight_layout()
plt.show()


#6. HEATMAP - NUMERICAL COORELATION

plt.figure(figsize=(10,6))
corr=df.select_dtypes(include='number').corr()
sns.heatmap(corr,annot=True, cmap='coolwarm',fmt='.2f')
plt.title('Numerical Correlation')
plt.xlabel( 'Numerical Variables')
plt.ylabel('Numerical Values')
plt.tight_layout()
plt.show()



#STEP 7: CONCLUSION

print ("\nCONCLUSIONS\n")

print("A. Five Key Findings:\n")
print("1. Loan Purpose: Debt Consolidation has the highest default rate among all loan purposes in the dataset. This suggests that borrowers taking loans to manage existing debts may require closer evaluation.")
print("2. Largest Defaulted Loans: By analysing the top 10 largest loans among borrowers who defaulted, we identified 10 records of borrowers with defaulted loans. This helps us examine the loan amounts associated with some of the larger defaults.")
print("3. Borrower's Income: The average annual income of borrowers who defaulted is approximately Rs. 49,126. This gives us an idea of the income level of borrowers who failed to repay their loans.")
print("4. Previous Default History: A total of 5,745 borrowers had a previous default history. This highlights the importance of considering past repayment behaviour while assessing credit risk.")
print("5. Loan Grade: Loan Grade G has the highest average interest rate among all loan grades. This indicates that borrowers in this category are charged higher interest rates, which may reflect a higher perceived lending risk.\n")

print("B. Limitations of the Analysis:\n")
print("The dataset contains missing values in the person_emp_length and loan_int_rate columns, which may affect the accuracy of some calculations.\nAdditionally, this analysis identifies patterns and relationships but cannot establish that a particular factor directly causes loan defaults.\n")

print("C. Suggestions & Decisions:\n")
print("1. Financial institutions should carefully evaluate borrowers applying for debt consolidation loans and assess their existing financial commitments and repayment capacity.")
print("2. Previous default history, income, loan amount and credit grade should be considered together when assessing a borrower's eligibility and determining suitable loan terms.")

