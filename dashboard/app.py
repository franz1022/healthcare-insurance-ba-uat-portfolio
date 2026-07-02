from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from dashboard.data_loader import (
    calculate_kpis,
    dataframe_to_csv,
    filter_exceptions,
    filter_payment_records,
    load_dashboard_data,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REPORT = (
    PROJECT_ROOT
    / "reports"
    / "case03_validation_report_generated.xlsx"
)
WORKFLOW_IMAGE = (
    PROJECT_ROOT
    / "diagrams"
    / "case03_operations_validation_workflow.png"
)


st.set_page_config(
    page_title="Healthcare Operations Validation",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(show_spinner=False)
def load_from_path(
    path_string: str,
    modified_time: float,
) -> dict[str, pd.DataFrame]:
    del modified_time
    return load_dashboard_data(Path(path_string))


@st.cache_data(show_spinner=False)
def load_from_upload(
    file_bytes: bytes,
) -> dict[str, pd.DataFrame]:
    return load_dashboard_data(file_bytes)


def load_selected_source() -> tuple[dict[str, pd.DataFrame], str]:
    st.sidebar.header("Data Source")

    use_uploaded_file = st.sidebar.toggle(
        "Upload another validation report",
        value=False,
    )

    if use_uploaded_file:
        uploaded_file = st.sidebar.file_uploader(
            "Upload an Excel validation report",
            type=["xlsx"],
        )

        if uploaded_file is None:
            st.info(
                "Upload a Case 03 validation report to continue, "
                "or turn off the upload option to use the repository report."
            )
            st.stop()

        return (
            load_from_upload(uploaded_file.getvalue()),
            uploaded_file.name,
        )

    if not DEFAULT_REPORT.exists():
        st.error(
            "The repository report could not be found:\n\n"
            f"`{DEFAULT_REPORT}`\n\n"
            "Run the validation engine first:\n\n"
            "`python -m scripts.validate_case03_operations`"
        )
        st.stop()

    return (
        load_from_path(
            str(DEFAULT_REPORT),
            DEFAULT_REPORT.stat().st_mtime,
        ),
        DEFAULT_REPORT.name,
    )


def show_metric_row(kpis: dict[str, float | int]) -> None:
    columns = st.columns(5)

    columns[0].metric(
        "Payment Records",
        f"{kpis['total_records']:,}",
    )
    columns[1].metric(
        "OK",
        f"{kpis['ok_records']:,}",
    )
    columns[2].metric(
        "Need Check",
        f"{kpis['need_check_records']:,}",
    )
    columns[3].metric(
        "Pass Rate",
        f"{kpis['pass_rate']:.1%}",
    )
    columns[4].metric(
        "Exception Items",
        f"{kpis['exception_items']:,}",
    )

    secondary_columns = st.columns(4)
    secondary_columns[0].metric(
        "High / Critical",
        f"{kpis['high_critical']:,}",
    )
    secondary_columns[1].metric(
        "Net Fee Difference",
        f"{kpis['fee_difference']:,.2f}",
    )
    secondary_columns[2].metric(
        "Account Mismatches",
        f"{kpis['account_mismatches']:,}",
    )
    secondary_columns[3].metric(
        "Master-Field Issues",
        f"{kpis['master_field_issues']:,}",
    )


def show_overview(
    data: dict[str, pd.DataFrame],
    source_name: str,
) -> None:
    kpis = calculate_kpis(data)

    st.subheader("Validation Overview")
    st.caption(f"Source: {source_name}")
    show_metric_row(kpis)

    status_counts = (
        data["Payment_Validation"]["Validation_Status"]
        .astype(str)
        .value_counts()
        .rename_axis("Status")
        .to_frame("Records")
    )

    exception_counts = (
        data["Exception_Detail"]["Exception_Type"]
        .astype(str)
        .value_counts()
        .rename_axis("Exception Type")
        .to_frame("Items")
    )

    left, right = st.columns(2)

    with left:
        st.markdown("#### Payment Status")
        st.bar_chart(status_counts)

    with right:
        st.markdown("#### Exception Distribution")
        st.bar_chart(exception_counts)

    insurer_summary = data["Payment_Summary"].copy()
    numeric_columns = [
        "Total_Records",
        "OK_Records",
        "Need_Check_Records",
        "Exception_Items",
        "Reported_Payment",
        "Expected_Payment",
        "Difference",
    ]

    for column in numeric_columns:
        insurer_summary[column] = pd.to_numeric(
            insurer_summary[column],
            errors="coerce",
        )

    st.markdown("#### Insurer Summary")
    st.dataframe(
        insurer_summary,
        width="stretch",
        hide_index=True,
        column_config={
            "Reported_Payment": st.column_config.NumberColumn(
                format="%.2f"
            ),
            "Expected_Payment": st.column_config.NumberColumn(
                format="%.2f"
            ),
            "Difference": st.column_config.NumberColumn(
                format="%.2f"
            ),
        },
    )

    if WORKFLOW_IMAGE.exists():
        with st.expander("View the Case 03 validation workflow"):
            st.image(
                str(WORKFLOW_IMAGE),
                width="stretch",
            )


def show_payment_tab(data: dict[str, pd.DataFrame]) -> None:
    payments = data["Payment_Validation"].copy()

    st.subheader("Payment Validation")

    filter_columns = st.columns(2)

    insurer_options = sorted(
        payments["Insurer_Code"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )
    status_options = sorted(
        payments["Validation_Status"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_insurers = filter_columns[0].multiselect(
        "Insurer",
        insurer_options,
        default=insurer_options,
    )
    selected_statuses = filter_columns[1].multiselect(
        "Validation status",
        status_options,
        default=status_options,
    )

    filtered = filter_payment_records(
        payments,
        selected_insurers,
        selected_statuses,
    )

    st.caption(
        f"Showing {len(filtered):,} of {len(payments):,} payment records."
    )

    preferred_columns = [
        "Record_ID",
        "Member_ID",
        "Insurer_Code",
        "Plan_Type",
        "Clinic_ID",
        "Doctor_ID",
        "Service_Type",
        "Payment_to_Clinic",
        "Expected_Agreed_Fee",
        "Fee_Difference",
        "Validation_Status",
        "Exception_Count",
        "Exception_Reasons",
    ]
    visible_columns = [
        column
        for column in preferred_columns
        if column in filtered.columns
    ]

    st.dataframe(
        filtered[visible_columns],
        width="stretch",
        hide_index=True,
        column_config={
            "Payment_to_Clinic": st.column_config.NumberColumn(
                format="%.2f"
            ),
            "Expected_Agreed_Fee": st.column_config.NumberColumn(
                format="%.2f"
            ),
            "Fee_Difference": st.column_config.NumberColumn(
                format="%.2f"
            ),
        },
    )

    st.download_button(
        "Download filtered payment records",
        data=dataframe_to_csv(filtered),
        file_name="case03_filtered_payment_validation.csv",
        mime="text/csv",
    )


def show_exception_tab(data: dict[str, pd.DataFrame]) -> None:
    exceptions = data["Exception_Detail"].copy()

    st.subheader("Exception Detail")

    filter_columns = st.columns(2)

    severity_options = sorted(
        exceptions["Severity"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )
    exception_options = sorted(
        exceptions["Exception_Type"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_severities = filter_columns[0].multiselect(
        "Severity",
        severity_options,
        default=severity_options,
    )
    selected_exception_types = filter_columns[1].multiselect(
        "Exception type",
        exception_options,
        default=exception_options,
    )

    filtered = filter_exceptions(
        exceptions,
        selected_severities,
        selected_exception_types,
    )

    st.caption(
        f"Showing {len(filtered):,} of {len(exceptions):,} exception items."
    )

    summary = (
        filtered.groupby(
            ["Severity", "Exception_Type"],
            dropna=False,
        )
        .size()
        .reset_index(name="Items")
        .sort_values(
            ["Items", "Severity"],
            ascending=[False, True],
        )
    )

    if not summary.empty:
        st.bar_chart(
            summary.set_index("Exception_Type")["Items"]
        )

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True,
    )

    st.download_button(
        "Download filtered exceptions",
        data=dataframe_to_csv(filtered),
        file_name="case03_filtered_exception_detail.csv",
        mime="text/csv",
    )


def show_account_tab(data: dict[str, pd.DataFrame]) -> None:
    accounts = data["Account_Result"].copy()

    st.subheader("Account Verification")

    outcome_counts = (
        accounts["Derived_Outcome"]
        .astype(str)
        .value_counts()
        .rename_axis("Derived Outcome")
        .to_frame("Accounts")
    )
    st.bar_chart(outcome_counts)

    st.dataframe(
        accounts,
        width="stretch",
        hide_index=True,
    )


def show_master_field_tab(
    data: dict[str, pd.DataFrame],
) -> None:
    fields = data["Master_Field_Result"].copy()

    st.subheader("Master-Field Comparison")

    result_counts = (
        fields["Comparison_Result"]
        .astype(str)
        .value_counts()
        .rename_axis("Comparison Result")
        .to_frame("Fields")
    )
    st.bar_chart(result_counts)

    result_options = sorted(
        fields["Comparison_Result"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )
    selected_results = st.multiselect(
        "Comparison result",
        result_options,
        default=result_options,
    )

    filtered = fields[
        fields["Comparison_Result"]
        .astype(str)
        .isin(selected_results)
    ].reset_index(drop=True)

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True,
    )

    st.download_button(
        "Download filtered master-field results",
        data=dataframe_to_csv(filtered),
        file_name="case03_filtered_master_field_results.csv",
        mime="text/csv",
    )


def show_about_tab() -> None:
    st.subheader("About This Portfolio Dashboard")

    st.markdown(
        """
This dashboard presents the output of a synthetic healthcare
operations-validation workflow.

**Workflow**

```text
Synthetic Input Workbook
→ Python Validation Engine
→ Record-Level Results
→ Exception Detail
→ Aggregated Metrics
→ Streamlit Dashboard
```

**Privacy**

All organisations, member records, doctors, clinics, insurers,
payments, account outcomes and identifiers are synthetic. No
confidential production data is included.

**Reproduce**

```powershell
.\\.venv\\Scripts\\python.exe -m scripts.validate_case03_operations
.\\.venv\\Scripts\\streamlit.exe run dashboard/app.py
```
"""
    )


def main() -> None:
    st.title("Healthcare Operations Validation Dashboard")
    st.caption(
        "Case 03 · BA, UAT and Data Validation Portfolio"
    )

    try:
        data, source_name = load_selected_source()
    except Exception as error:
        st.error(f"Unable to load the validation report: {error}")
        st.stop()

    (
        overview_tab,
        payment_tab,
        exception_tab,
        account_tab,
        field_tab,
        about_tab,
    ) = st.tabs(
        [
            "Overview",
            "Payment Validation",
            "Exceptions",
            "Account Verification",
            "Master Fields",
            "About",
        ]
    )

    with overview_tab:
        show_overview(data, source_name)

    with payment_tab:
        show_payment_tab(data)

    with exception_tab:
        show_exception_tab(data)

    with account_tab:
        show_account_tab(data)

    with field_tab:
        show_master_field_tab(data)

    with about_tab:
        show_about_tab()


if __name__ == "__main__":
    main()
