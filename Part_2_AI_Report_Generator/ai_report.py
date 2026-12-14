import ollama

MODEL_NAME = "llama3.2:3b"


def generate_ai_report(kpis):

    prompt = f"""
You are a senior banking financial analyst.

All money values are in Indian Rupees (₹).

Use ONLY the KPI values provided below.

Generate:

1. Executive Summary
2. Key Business Insights
3. Management Recommendations

KPIs:

{kpis}

Important:
- Do not invent numbers.
- Do not perform additional calculations.
- Use only the provided KPI values.
- Present amounts in ₹.
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def answer_predefined_question(question, kpis):

    q = question.lower().strip()

    if "overdue" in q:

        return (
            f"There are "
            f"{kpis['Overdue Loans']} overdue loans "
            f"in the portfolio."
        )

    elif "outstanding" in q:

        return (
            f"The total outstanding amount is "
            f"₹{kpis['Outstanding Amount']:,.2f}"
        )

    elif "total loans" in q:

        return (
            f"The bank currently has "
            f"{kpis['Total Loans']} loans."
        )

    elif "customers" in q:

        return (
            f"The bank serves "
            f"{kpis['Total Customers']} customers."
        )

    elif "loan amount" in q:

        return (
            f"The total loan amount is "
            f"₹{kpis['Total Loan Amount']:,.2f}"
        )

    elif "amount due" in q:

        return (
            f"The total amount due is "
            f"₹{kpis['Total Amount Due']:,.2f}"
        )

    elif "amount paid" in q:

        return (
            f"The total amount paid is "
            f"₹{kpis['Total Amount Paid']:,.2f}"
        )

    return None


def ask_ai_question(context, question, kpis):

    predefined_answer = answer_predefined_question(
        question,
        kpis
    )

    if predefined_answer:
        return predefined_answer

    prompt = f"""
You are a banking financial analyst.

Use ONLY the information provided below.

Context:

{context}

Question:

{question}

Rules:
- Do NOT invent numbers.
- Do NOT perform unsupported calculations.
- If the answer is not available in the provided data,
  reply with:
  'Data not available in current analysis.'
- All currency values are in Indian Rupees (₹).
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]