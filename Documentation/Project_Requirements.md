# Project Requirements - Banking & Financial Risk Analytics

## 1. Generative AI Prompt

You are a data engineer. Design synthetic datasets for a fictional bank's risk analytics project. Produce a data dictionary (field name, data type, allowed values, description) for four tables: Customer_Details (500 rows), Loan_Applications (700), Repayment_History (3,000), Branch_Details (20). Use fictional Indian names and cities, with no real personal data. Define the keys: Customer_ID, Loan_ID, Repayment_ID and Branch_ID must be unique, and foreign keys must always reference existing parent records. Loan terms must be realistic by loan type (Personal, Home, Vehicle). Explain how the relationships are maintained and list validation checks to run after generating the data.

## 2. Tables, Keys and Relationships

| Sheet | Rows | Primary key | Foreign keys |
|---|---|---|---|
| Branch_Details | 20 | Branch_ID (BR001-BR020) | None |
| Customer_Details | 500 | Customer_ID (CUST0001...) | Branch_ID |
| Loan_Applications | 700 | Loan_ID (LN00001...) | Customer_ID, Branch_ID |
| Repayment_History | 3000 | Repayment_ID (RP000001...) | Loan_ID |

- One branch has many customers and many loans.
- One customer can have one or more loans.
- One loan has many repayments.

## 3. Data Dictionary

### Customer_Details
| Field | Type | Allowed values / rule |
|---|---|---|
| Customer_ID | Text | Unique, CUST + 4 digits |
| Customer_Name | Text | Fake names only |
| Age | Integer | 21-65 in clean data |
| Employment_Type | Text | Salaried, Self-Employed, Business Owner, Freelancer |
| Monthly_Income | Number | 15,000-250,000 (INR) |
| City | Text | Hyderabad, Mumbai, Delhi, Bengaluru, Chennai, Pune, Kolkata, Ahmedabad |
| Branch_ID | Text | Must exist in Branch_Details |

### Loan_Applications
| Field | Type | Allowed values / rule |
|---|---|---|
| Loan_ID | Text | Unique, LN + 5 digits |
| Customer_ID | Text | Must exist in Customer_Details |
| Loan_Type | Text | Personal, Home, Vehicle |
| Loan_Amount | Number | Personal 50k-10 lakh; Home 10-80 lakh; Vehicle 2-15 lakh |
| Interest_Rate | Number | Personal 10-16%; Home 7-10%; Vehicle 8-12% |
| Loan_Tenure_Months | Integer | Personal 12-60; Home 120-240; Vehicle 24-84 |
| EMI_Amount | Number | Computed with the standard EMI formula |
| Application_Date | Date | 2022-01-01 to 2025-12-31 |
| Loan_Status | Text | Approved, Rejected, Pending |
| Branch_ID | Text | Must exist in Branch_Details |

### Repayment_History
| Field | Type | Allowed values / rule |
|---|---|---|
| Repayment_ID | Text | Unique, RP + 6 digits |
| Loan_ID | Text | Must exist in Loan_Applications |
| Due_Date | Date | Scheduled repayment date |
| Payment_Date | Date | Blank if unpaid |
| Amount_Due | Number | Scheduled EMI amount |
| Amount_Paid | Number | <= Amount_Due, or 0 |
| Payment_Status | Text | Paid, Pending, Overdue, Partially Paid |

### Branch_Details
| Field | Type | Allowed values / rule |
|---|---|---|
| Branch_ID | Text | Unique, BR + 3 digits |
| Branch_Name | Text | Fictional names |
| City | Text | Same city list as customers |
| Region | Text | North, South, East, West |

## 4. Keeping Data Fictional
Names come from random first and last name lists. No real phone numbers, emails, PAN or Aadhaar. Branch names are invented.

## 5. Unique IDs
IDs are generated with a counter and zero-padding, so they cannot collide.

## 6. Linking Records
Child tables pick their foreign keys only from IDs that already exist in the parent table.

## 7. Validation Checks
Check row counts, orphan IDs and value ranges after generation.