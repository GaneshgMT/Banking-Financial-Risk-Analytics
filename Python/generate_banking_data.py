"""
generate_banking_data.py
Generates a fictional banking dataset (4 sheets) with deliberate data-quality
issues and saves it as Excel/Banking_Risk_Analysis_Raw.xlsx.
An issues log is saved to Documentation/Data_Quality_Issues_Log.csv.

Run from the project root:  python Python/generate_banking_data.py
All data is synthetic. No real people or banks are represented.
"""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
from faker import Faker
from openpyxl.utils import get_column_letter

# ----------------------------- SETTINGS ---------------------------------
SEED = 42                      # same seed = same data every run
N_BRANCHES, N_CUSTOMERS, N_LOANS, N_REPAYMENTS = 20, 500, 700, 3000
START = date(2022, 1, 1)       # earliest application date
AS_OF = date(2025, 12, 31)     # "today" for the bank's data

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "Excel" / "Banking_Risk_Analysis_Raw.xlsx"
LOG_PATH = ROOT / "Documentation" / "Data_Quality_Issues_Log.csv"

random.seed(SEED)
Faker.seed(SEED)
fake = Faker("en_IN")

CITIES = {"Hyderabad": "South", "Bengaluru": "South", "Chennai": "South",
          "Mumbai": "West", "Pune": "West", "Ahmedabad": "West",
          "Delhi": "North", "Kolkata": "East"}
EMPLOYMENT = {  # type: monthly income range (INR)
    "Salaried": (20_000, 120_000), "Self-Employed": (25_000, 180_000),
    "Business Owner": (40_000, 250_000), "Freelancer": (15_000, 90_000)}
LOAN_SPECS = {
    "Personal": dict(amt=(50_000, 1_000_000), rate=(10, 16), tenures=[12, 24, 36, 48, 60]),
    "Home": dict(amt=(1_000_000, 8_000_000), rate=(7, 10), tenures=[120, 180, 240]),
    "Vehicle": dict(amt=(200_000, 1_500_000), rate=(8, 12), tenures=[24, 36, 48, 60, 72, 84])}


# ----------------------------- HELPERS ----------------------------------
def rand_date(a, b):
    return a + timedelta(days=random.randint(0, (b - a).days))


def add_months(d, k):
    return (pd.Timestamp(d) + pd.DateOffset(months=k)).date()


def calc_emi(principal, annual_rate, months):
    r = annual_rate / 12 / 100
    return round(principal * r * (1 + r) ** months / ((1 + r) ** months - 1), 2)


# ------------------------ CLEAN DATA GENERATION --------------------------
def make_branches():
    areas = ["Main Branch", "Market Road", "Station Road"]
    city_list = list(CITIES)
    rows = []
    for i in range(N_BRANCHES):
        city = city_list[i % len(city_list)]
        rows.append({"Branch_ID": f"BR{i + 1:03d}",
                     "Branch_Name": f"{city} {areas[i // len(city_list)]}",
                     "City": city, "Region": CITIES[city]})
    return pd.DataFrame(rows)


def make_customers(branches):
    branch_list = branches.to_dict("records")
    rows = []
    for i in range(1, N_CUSTOMERS + 1):
        b = random.choice(branch_list)
        emp = random.choice(list(EMPLOYMENT))
        lo, hi = EMPLOYMENT[emp]
        rows.append({
            "Customer_ID": f"CUST{i:04d}",
            "Customer_Name": f"{fake.first_name()} {fake.last_name()}",
            "Age": random.randint(21, 65),
            "Employment_Type": emp,
            "Monthly_Income": int(round(random.uniform(lo, hi) / 500) * 500),
            "City": b["City"],
            "Branch_ID": b["Branch_ID"]})
    return pd.DataFrame(rows)


def make_loans(customers):
    cust_branch = dict(zip(customers["Customer_ID"], customers["Branch_ID"]))
    ids = list(cust_branch)
    # every customer gets one loan; the remaining loans go to random customers
    owners = ids + random.choices(ids, k=N_LOANS - len(ids))
    random.shuffle(owners)
    rows = []
    for i, cust in enumerate(owners, 1):
        ltype = random.choices(list(LOAN_SPECS), weights=[45, 25, 30])[0]
        spec = LOAN_SPECS[ltype]
        amount = int(round(random.uniform(*spec["amt"]) / 1000) * 1000)
        rate = round(random.uniform(*spec["rate"]), 2)
        tenure = random.choice(spec["tenures"])
        rows.append({
            "Loan_ID": f"LN{i:05d}", "Customer_ID": cust, "Loan_Type": ltype,
            "Loan_Amount": amount, "Interest_Rate": rate,
            "Loan_Tenure_Months": tenure, "EMI_Amount": calc_emi(amount, rate, tenure),
            "Application_Date": rand_date(START, AS_OF),
            "Loan_Status": random.choices(["Approved", "Rejected", "Pending"],
                                          weights=[70, 15, 15])[0],
            "Branch_ID": cust_branch[cust]})
    return pd.DataFrame(rows)


def make_repayments(loans):
    # 1) every EMI that has fallen due by AS_OF on an approved loan
    pool = []
    for ln in loans[loans["Loan_Status"] == "Approved"].to_dict("records"):
        for k in range(1, ln["Loan_Tenure_Months"] + 1):
            due = add_months(ln["Application_Date"], k)
            if due > AS_OF:
                break
            pool.append((ln["Loan_ID"], due, ln["EMI_Amount"]))
    # 2) sample the required number of repayment records
    chosen = random.sample(pool, min(N_REPAYMENTS, len(pool)))
    chosen.sort(key=lambda x: (x[0], x[1]))
    rows = []
    for i, (loan_id, due, emi) in enumerate(chosen, 1):
        roll = random.random()
        pay_date, paid, status = None, 0.0, None
        if roll < 0.68:                                   # paid on time
            pay_date, paid, status = due + timedelta(days=random.randint(-2, 5)), emi, "Paid"
        elif roll < 0.80:                                 # paid late
            pay_date, paid, status = due + timedelta(days=random.randint(6, 60)), emi, "Paid"
        elif roll < 0.90:                                 # partial payment
            pay_date = due + timedelta(days=random.randint(0, 20))
            paid, status = round(emi * random.uniform(0.3, 0.9), 2), "Partially Paid"
        else:                                             # nothing paid
            status = "Pending" if (AS_OF - due).days <= 15 else "Overdue"
        if pay_date and pay_date > AS_OF:
            pay_date = AS_OF
        rows.append({"Repayment_ID": f"RP{i:06d}", "Loan_ID": loan_id,
                     "Due_Date": due, "Payment_Date": pay_date,
                     "Amount_Due": emi, "Amount_Paid": paid, "Payment_Status": status})
    return pd.DataFrame(rows)


def validate_clean_data(b, c, l, r):
    """Checks run BEFORE data-quality issues are introduced."""
    for df, key in [(b, "Branch_ID"), (c, "Customer_ID"), (l, "Loan_ID"), (r, "Repayment_ID")]:
        assert df[key].is_unique, f"Duplicate {key}"
    assert c["Branch_ID"].isin(b["Branch_ID"]).all(), "Customer with unknown branch"
    assert l["Customer_ID"].isin(c["Customer_ID"]).all(), "Loan with unknown customer"
    assert l["Branch_ID"].isin(b["Branch_ID"]).all(), "Loan with unknown branch"
    assert r["Loan_ID"].isin(l["Loan_ID"]).all(), "Repayment with unknown loan"
    assert (r["Amount_Paid"] <= r["Amount_Due"]).all(), "Paid more than due"
    print("Clean-data validation passed.")


# ------------------------ DATA-QUALITY ISSUES ----------------------------
WHY = {
    "Missing value": "Blanks distort averages and totals and can break calculations.",
    "Inconsistent label": "One category is counted as several groups in pivots and Power BI.",
    "Inconsistent date format": "Text dates are not real dates, so sorting, trends and overdue days fail.",
    "Unusual value": "Impossible or extreme values distort totals, averages and risk flags.",
    "Duplicate customer record": "Duplicate IDs inflate customer counts and double-count loans in joins.",
    "Orphan Customer_ID": "The loan cannot link to a customer, so it drops out of customer analysis."}

DATE_FORMATS = ["%d/%m/%Y", "%d-%b-%Y", "%Y/%m/%d"]
CITY_VAR = {"Hyderabad": ["hyderabad", "HYDERABAD", "Hyderabad "],
            "Bengaluru": ["Bangalore", "bengaluru", "BENGALURU"],
            "Mumbai": ["mumbai", "Bombay", "MUMBAI"], "Delhi": ["delhi", "New Delhi", "DELHI"],
            "Chennai": ["chennai", "Madras", "CHENNAI"], "Pune": ["pune", "PUNE"],
            "Kolkata": ["kolkata", "Calcutta", "KOLKATA"], "Ahmedabad": ["ahmedabad", "AHMEDABAD"]}
EMP_VAR = {"Salaried": ["salaried", "SALARIED"],
           "Self-Employed": ["Self Employed", "self-employed", "SELF EMPLOYED"],
           "Business Owner": ["Business owner", "BusinessOwner"],
           "Freelancer": ["freelancer", "Free-lancer"]}
LOAN_STATUS_VAR = {"Approved": ["approved", "APPROVED", "Approve"],
                   "Rejected": ["rejected", "REJECTED", "Reject"],
                   "Pending": ["pending", "PENDING", "Pendng"]}
PAY_STATUS_VAR = {"Paid": ["paid", "PAID"], "Partially Paid": ["Part Paid", "partially paid", "PARTIAL"],
                  "Overdue": ["overdue", "OVERDUE", "Over due"], "Pending": ["pending", "PENDING"]}


class IssueLogger:
    def __init__(self):
        self.rows, self.used = [], set()

    def pick(self, df, sheet, col, n, need_value=True, allowed=None):
        cands = [i for i in df.index
                 if (sheet, col, i) not in self.used
                 and (not need_value or pd.notna(df.at[i, col]))
                 and (allowed is None or df.at[i, col] in allowed)]
        chosen = random.sample(cands, n)
        self.used.update((sheet, col, i) for i in chosen)
        return chosen

    def record(self, sheet, idx, col, issue, original, new):
        self.rows.append({"Sheet": sheet, "Excel_Row": idx + 2, "Column": col,
                          "Issue_Type": issue, "Original_Value": original,
                          "Value_In_Raw_File": new, "Why_It_Matters": WHY[issue]})


def set_missing(log, df, sheet, col, n):
    for i in log.pick(df, sheet, col, n):
        log.record(sheet, i, col, "Missing value", df.at[i, col], "(blank)")
        df.at[i, col] = None


def set_values(log, df, sheet, col, n, issue, values):
    for i in log.pick(df, sheet, col, n):
        new = random.choice(values)
        log.record(sheet, i, col, issue, df.at[i, col], new)
        df.at[i, col] = new


def set_label_variants(log, df, sheet, col, n, variants):
    for i in log.pick(df, sheet, col, n, allowed=set(variants)):
        orig = df.at[i, col]
        new = random.choice(variants[orig])
        log.record(sheet, i, col, "Inconsistent label", orig, repr(new))
        df.at[i, col] = new


def mix_date_formats(log, df, sheet, col, n):
    for i in log.pick(df, sheet, col, n):
        orig = df.at[i, col]
        new = orig.strftime(random.choice(DATE_FORMATS))
        log.record(sheet, i, col, "Inconsistent date format", orig.isoformat(), new)
        df.at[i, col] = new


def inject_issues(customers, loans, repayments):
    log = IssueLogger()
    c, l, r = [d.astype(object).copy() for d in (customers, loans, repayments)]
    S1, S2, S3 = "Customer_Details", "Loan_Applications", "Repayment_History"

    # ---- Customer_Details ----
    for col, n in [("Monthly_Income", 15), ("Age", 10), ("City", 8), ("Employment_Type", 8)]:
        set_missing(log, c, S1, col, n)
    set_label_variants(log, c, S1, "City", 30, CITY_VAR)
    set_label_variants(log, c, S1, "Employment_Type", 25, EMP_VAR)
    set_values(log, c, S1, "Age", 8, "Unusual value", [5, 17, 150, -3, 0])
    set_values(log, c, S1, "Monthly_Income", 8, "Unusual value", [9_999_999, 2_500_000, -15_000, 0])

    # ---- Loan_Applications ----
    for col, n in [("Interest_Rate", 8), ("EMI_Amount", 8), ("Application_Date", 5)]:
        set_missing(log, l, S2, col, n)
    mix_date_formats(log, l, S2, "Application_Date", 80)
    set_label_variants(log, l, S2, "Loan_Status", 40, LOAN_STATUS_VAR)
    set_values(log, l, S2, "Loan_Amount", 5, "Unusual value", [99_999_999, -500_000, 1])
    set_values(log, l, S2, "Interest_Rate", 4, "Unusual value", [0, 45, -2])
    set_values(log, l, S2, "Loan_Tenure_Months", 3, "Unusual value", [0, 999])
    set_values(log, l, S2, "Customer_ID", 3, "Orphan Customer_ID", ["CUST9001", "CUST9002", "CUST9003"])

    # ---- Repayment_History ----
    set_missing(log, r, S3, "Payment_Date", 10)       # only picks rows that had a date
    set_missing(log, r, S3, "Amount_Paid", 6)
    mix_date_formats(log, r, S3, "Due_Date", 150)
    mix_date_formats(log, r, S3, "Payment_Date", 150)
    set_label_variants(log, r, S3, "Payment_Status", 60, PAY_STATUS_VAR)
    for i in log.pick(r, S3, "Amount_Paid", 8):       # paid more than due
        new = round(r.at[i, "Amount_Due"] * random.uniform(1.5, 3), 2)
        log.record(S3, i, "Amount_Paid", "Unusual value", r.at[i, "Amount_Paid"], new)
        r.at[i, "Amount_Paid"] = new
    set_values(log, r, S3, "Amount_Due", 3, "Unusual value", [-5000, 0])

    # ---- Duplicate customers (added last, at the bottom of the sheet) ----
    originals = random.sample(list(c.index), 10)
    new_rows = []
    for k, i in enumerate(originals):
        row = c.loc[i].copy()
        note = f"Exact copy of Excel row {i + 2}"
        inc = row["Monthly_Income"]
        if k < 3 and isinstance(inc, (int, float)) and pd.notna(inc) and inc > 0:
            row["Monthly_Income"] = int(inc * 1.1)    # conflicting duplicate
            note = f"Copy of Excel row {i + 2} with a different Monthly_Income"
        new_rows.append(row)
        log.record(S1, len(c) + k, "Customer_ID", "Duplicate customer record",
                   note, row["Customer_ID"])
    c = pd.concat([c, pd.DataFrame(new_rows)], ignore_index=True)

    log_df = pd.DataFrame(log.rows).sort_values(["Sheet", "Excel_Row"]).reset_index(drop=True)
    log_df.insert(0, "Issue_No", range(1, len(log_df) + 1))
    return c, l, r, log_df


# ----------------------------- EXPORT -----------------------------------
def export_workbook(sheets):
    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(RAW_PATH, engine="openpyxl",
                        date_format="YYYY-MM-DD", datetime_format="YYYY-MM-DD") as writer:
        for name, df in sheets.items():
            df.to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            ws.freeze_panes = "A2"
            for j, col in enumerate(df.columns, 1):
                longest = max([len(str(col))] + [len(str(v)) for v in df[col].head(200)])
                ws.column_dimensions[get_column_letter(j)].width = min(longest + 2, 28)


def main():
    branches = make_branches()
    customers = make_customers(branches)
    loans = make_loans(customers)
    repayments = make_repayments(loans)
    validate_clean_data(branches, customers, loans, repayments)

    c, l, r, log_df = inject_issues(customers, loans, repayments)
    export_workbook({"Customer_Details": c, "Loan_Applications": l,
                     "Repayment_History": r, "Branch_Details": branches})
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    log_df.to_csv(LOG_PATH, index=False, encoding="utf-8-sig")

    print(f"\nWorkbook saved: {RAW_PATH}")
    print(f"Issue log saved: {LOG_PATH}")
    print(f"Rows -> Customers: {len(c)}, Loans: {len(l)}, "
          f"Repayments: {len(r)}, Branches: {len(branches)}")
    print("\nIssues introduced by type:")
    print(log_df["Issue_Type"].value_counts().to_string())


if __name__ == "__main__":
    main()