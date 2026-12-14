import streamlit as st

from validation import load_and_validate_workbook

from analysis import (
    calculate_kpis,
    risk_distribution,
    loan_type_summary,
    branch_performance,
    generate_business_context
)

from ai_report import (
    generate_ai_report,
    ask_ai_question
)

from report_builder import build_report


st.set_page_config(
    page_title="Banking Financial Risk Analytics",
    layout="wide"
)

st.title("🏦 Banking Financial Risk Analytics")
st.subheader(
    "AI-Powered Financial Analysis & Report Generator"
)

uploaded_file = st.file_uploader(
    "Upload Banking_Risk_Analysis_Cleaned.xlsx",
    type=["xlsx"]
)

if uploaded_file:

    try:

        data = load_and_validate_workbook(
            uploaded_file
        )

        st.success(
            "Workbook validation completed successfully."
        )

        kpis = calculate_kpis(data)

        business_context = generate_business_context(
            data
        )

        # ====================================
        # KPI SECTION
        # ====================================

        st.header("📊 Key Performance Indicators")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Customers",
            f"{kpis['Total Customers']:,}"
        )

        col2.metric(
            "Total Loans",
            f"{kpis['Total Loans']:,}"
        )

        col3.metric(
            "Overdue Loans",
            f"{kpis['Overdue Loans']:,}"
        )

        col4, col5, col6 = st.columns(3)

        col4.metric(
            "Total Loan Amount",
            f"₹ {kpis['Total Loan Amount']:,.2f}"
        )

        col5.metric(
            "Amount Due",
            f"₹ {kpis['Total Amount Due']:,.2f}"
        )

        col6.metric(
            "Amount Paid",
            f"₹ {kpis['Total Amount Paid']:,.2f}"
        )

        st.metric(
            "Outstanding Amount",
            f"₹ {kpis['Outstanding Amount']:,.2f}"
        )
        st.header("📈 Advanced KPIs")

        col7, col8, col9 = st.columns(3)

        col7.metric(
            "Collection Rate",
            f"{kpis['Collection Rate (%)']}%"
        )

        col8.metric(
             "Approval Rate",
             f"{kpis['Approval Rate (%)']}%"
        )

        col9.metric(
            "Outstanding Rate",
            f"{kpis['Outstanding Rate (%)']}%"
        )

        col10, col11, col12 = st.columns(3)

        col10.metric(
            "Total Branches",
             kpis["Total Branches"]
        )

        col11.metric(
            "High Risk Accounts",
            kpis["High Risk Accounts"]
        )

        col12.metric(
             "Average Loan Amount",
             f"₹ {kpis['Average Loan Amount']:,.2f}"
        )

        st.divider()

        # ====================================
        # RISK ANALYSIS
        # ====================================

        st.header("⚠ Risk Distribution")

        risk_df = risk_distribution(data)

        st.dataframe(
            risk_df,
            use_container_width=True
        )

        st.bar_chart(
            risk_df.set_index("Risk_Category")
        )

        st.divider()

        # ====================================
        # LOAN TYPE ANALYSIS
        # ====================================

        st.header("💰 Loan Type Analysis")

        loan_df = loan_type_summary(data)

        st.dataframe(
            loan_df,
            use_container_width=True
        )

        st.bar_chart(
            loan_df.set_index("Loan_Type")
        )

        st.divider()

        # ====================================
        # BRANCH PERFORMANCE
        # ====================================

        st.header("🏢 Branch Performance")

        branch_df = branch_performance(data)

        st.dataframe(
            branch_df,
            use_container_width=True
        )

        st.bar_chart(
            branch_df.set_index("Branch_Name")[
                "Total_Loan_Amount"
            ]
        )

        st.divider()

        # ====================================
        # AI REPORT
        # ====================================

        st.header("🤖 AI Financial Analysis")

        if st.button("Generate AI Report"):

             with st.spinner("Generating AI insights..."):

                    ai_report = generate_ai_report(
                        {
                         "KPIs": kpis,
                         "Business_Context": business_context
                        }
                    )

                    st.write(ai_report)

                 # Generate Word Report
                    report_file = build_report(
                        kpis=kpis,
                        ai_summary=ai_report,
                        branch_df=branch_df,
                        risk_df=risk_df,
                        loan_df=loan_df
                    )

                    st.success(
                        "Management Report generated successfully!"
                    )

                     # Download Word Report
                    with open(report_file, "rb") as file:

                        st.download_button(
                            label="📥 Download Management Report",
                            data=file.read(),
                            file_name="Management_Report.docx",
                            mime=(
                                "application/vnd.openxmlformats-officedocument."
                                "wordprocessingml.document"
                            )
                        )


        st.divider()

        # ====================================
        # Q&A SECTION
        # ====================================

        st.header("❓ Ask Questions About Data")

        question = st.text_input(
            "Ask a banking question"
        )

        if question:

            answer = ask_ai_question(
                str(
                    {
                        "KPIs": kpis,
                        "Business_Context": business_context
                    }
                ),
                question,
                kpis
            )

            st.write(answer)

    except Exception as e:

        st.error(
            f"Validation Error: {str(e)}"
        )