import argparse
import datetime
import numpy as np
import pandas as pd

from typing import Dict, Iterable, Tuple
import openpyxl
from openpyxl.styles import PatternFill, Font
from openpyxl.formatting.rule import FormulaRule
from openpyxl import load_workbook
import shutil

from config import resource_path
from sql_queries.queries import *
from validations.validations import validate_not_null


# function to parse arguments
def parse_arguments():
    parser = argparse.ArgumentParser(description="parse server name")
    parser.add_argument(
        '--server_name',
        type=str,
        required=True,
        help="The name of the server to connect to"
    )
    return parser.parse_args()


# Function to fetch data from a given table and column
def fetch_data(table_name, column_name, conn, cursor):
    query = get_select_query_with_column_name(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


# Function to print and return row count for a given table and column
def fetch_and_print_row_count(table_name, conn, cursor):
    query = get_select_query_row_count(table_name)
    cursor.execute(query)
    row_count = cursor.fetchone()[0]
    print(f"Row count for table {table_name}: {row_count}")
    return row_count


# Function to compare row counts between source and target tables
def fetch_and_compare_row_count(source_table_name, target_table_name, conn_source, cursor_source, conn_target,
                                cursor_target):
    source_row_count = fetch_and_print_row_count(source_table_name, conn_source, cursor_source)
    target_row_count = fetch_and_print_row_count(target_table_name, conn_target, cursor_target)

    if source_row_count == target_row_count:
        print(f"Row counts match for source and target tables: {source_row_count} rows")
        return True
    else:
        print(f"Row counts do NOT match! Source has {source_row_count} rows, and target has {target_row_count} rows.")
        return False


def fetch_datewise_counts_isolated(table_name, date_column, conn, cursor, timezone_conversion=False):
    if timezone_conversion:
        query = get_datewise_count_utc_to_pst_isolated(table_name, date_column)
    else:
        query = get_datewise_count_isolated(table_name, date_column)
    cursor.execute(query)
    results = cursor.fetchall()
    results = [
        (
            count,
            date.strftime('%Y-%m-%d') if isinstance(date, datetime.date) else date
        )
        for count, date in results
    ]
    columns = [date_column, "AssetCount"]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def compare_counts_isolated(source_data_frame, target_data_frame, count_column, source_date_column, target_date_column):
    # Sort by respective date columns
    source_data_frame_sorted = source_data_frame.sort_values(by=source_date_column).reset_index(drop=True)
    target_data_frame_sorted = target_data_frame.sort_values(by=target_date_column).reset_index(drop=True)

    # Initialize comparison DataFrame with dynamic date column names
    comparison_result = pd.DataFrame(columns=[
        f"{source_date_column}_Source",
        f"{target_date_column}_Target",
        "Value in Table 1",
        "Value in Table 2",
        "Match"
    ])

    source_idx = 0
    target_idx = 0

    while source_idx < len(source_data_frame_sorted) or target_idx < len(target_data_frame_sorted):
        if source_idx < len(source_data_frame_sorted):
            source_date = source_data_frame_sorted.iloc[source_idx][source_date_column]
            source_count = source_data_frame_sorted.iloc[source_idx][count_column]
        else:
            source_date = None
            source_count = None

        if target_idx < len(target_data_frame_sorted):
            target_date = target_data_frame_sorted.iloc[target_idx][target_date_column]
            target_count = target_data_frame_sorted.iloc[target_idx][count_column]
        else:
            target_date = None
            target_count = None

        if source_date == target_date and source_date is not None:
            match = "Match" if source_count == target_count else "Mismatch"
            temp_data_frame = pd.DataFrame([{
                f"{source_date_column}_Source": source_date,
                f"{target_date_column}_Target": target_date,
                "Value in Table 1": source_count,
                "Value in Table 2": target_count,
                "Match": match
            }])
            source_idx += 1
            target_idx += 1
        elif source_date is not None and (target_date is None or source_date < target_date):
            temp_data_frame = pd.DataFrame([{
                f"{source_date_column}_Source": source_date,
                f"{target_date_column}_Target": None,
                "Value in Table 1": source_count,
                "Value in Table 2": None,
                "Match": "Mismatch (Data Missing)"
            }])
            source_idx += 1
        elif target_date is not None and (source_date is None or target_date < source_date):
            temp_data_frame = pd.DataFrame([{
                f"{source_date_column}_Source": None,
                f"{target_date_column}_Target": target_date,
                "Value in Table 1": None,
                "Value in Table 2": target_count,
                "Match": "Mismatch (Data Missing)"
            }])
            target_idx += 1

        comparison_result = pd.concat([comparison_result, temp_data_frame], ignore_index=True)

    return comparison_result


# Function to fetch and validate not null for a given table and column
def fetch_and_validate_not_null(table_name, column_name, conn, cursor):
    data_frame = fetch_data(table_name, column_name, conn, cursor)
    validate_not_null(data_frame, column_name)


# Function to fetch datewise data for a given table and column
def fetch_datewise_data(table_name, column_name, conn, cursor, timezone_conversion=False):
    if timezone_conversion:
        query = get_datewise_count_utc_to_pst(table_name, column_name)
    else:
        query = get_datewise_count(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    results = [
        (
            count,
            date.strftime('%Y-%m-%d') if isinstance(date, datetime.date) else date
        )
        for count, date in results
    ]
    columns = [column[0] for column in cursor.description]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def compare_data(source_data_frame, target_data_frame, count_column, date_column='CreatedDate'):
    total_source_records = len(source_data_frame)
    total_target_records = len(target_data_frame)

    source_data_frame_sorted = source_data_frame.sort_values(by=date_column).reset_index(drop=True)
    target_data_frame_sorted = target_data_frame.sort_values(by=date_column).reset_index(drop=True)

    comparison_result = pd.DataFrame(columns=["CreatedDate", "Value in Table 1", "Value in Table 2", "Match"])

    source_idx = 0
    target_idx = 0

    while source_idx < len(source_data_frame_sorted) or target_idx < len(target_data_frame_sorted):
        if source_idx < len(source_data_frame_sorted):
            source_date = source_data_frame_sorted.iloc[source_idx][date_column]
            source_count = source_data_frame_sorted.iloc[source_idx][count_column]
        else:
            source_date = None
            source_count = None

        if target_idx < len(target_data_frame_sorted):
            target_date = target_data_frame_sorted.iloc[target_idx][date_column]
            target_count = target_data_frame_sorted.iloc[target_idx][count_column]
        else:
            target_date = None
            target_count = None

        if source_date == target_date:
            match = "Match" if str(source_count).strip() == str(target_count).strip() else "Mismatch"
            temp_data_frame = pd.DataFrame([{
                "CreatedDate": source_date,
                "Value in Table 1": source_count,
                "Value in Table 2": target_count,
                "Match": match
            }])
            source_idx += 1
            target_idx += 1
        elif source_date is not None and (target_date is None or source_date < target_date):
            temp_data_frame = pd.DataFrame([{
                "CreatedDate": source_date,
                "Value in Table 1": source_count,
                "Value in Table 2": None,
                "Match": "Mismatch (Data Missing)"
            }])
            source_idx += 1
        elif target_date is not None and (source_date is None or target_date < source_date):
            temp_data_frame = pd.DataFrame([{
                "CreatedDate": target_date,
                "Value in Table 1": None,
                "Value in Table 2": target_count,
                "Match": "Mismatch (Data Missing)"
            }])
            target_idx += 1

        comparison_result = pd.concat([comparison_result, temp_data_frame], ignore_index=True)
        comparison_result.attrs["total_source_records"] = total_source_records
        comparison_result.attrs["total_target_records"] = total_target_records
    return comparison_result


def fetch_distinct_review_status(table_name, conn, cursor):
    """Fetch distinct ReviewStatus values from a given table, filtering out NULL values."""
    query = get_distinct_review_status_query(table_name)
    cursor.execute(query)
    results = cursor.fetchall()

    # Convert results to a set, filtering out None values
    return {str(row[0]) for row in results if row[0] is not None}


def compare_review_status(conn_source, cursor_source, conn_target, cursor_target, conn_gold, cursor_gold):
    """Compare ReviewStatus values between Bronze, Silver, and Gold tables and return a DataFrame for reporting."""

    source_statuses = fetch_distinct_review_status("Bronze.[trsurd].[RolkaReviewStatus]", conn_source, cursor_source)
    target_statuses = fetch_distinct_review_status("Silver.[clm].[TRSURD_RolkaReviewStatus]", conn_target,
                                                   cursor_target)
    gold_statuses = fetch_distinct_review_status("Gold.[rolka].[DimRolkaReviewStatus]", conn_gold, cursor_gold)

    # ✅ Filter out None values and convert everything to strings before sorting
    all_statuses = sorted(set(filter(None, source_statuses | target_statuses | gold_statuses)))

    comparison_result = pd.DataFrame(columns=["ReviewStatus", "In Bronze", "In Silver", "In Gold", "Match"])

    for status in all_statuses:
        in_bronze = status in source_statuses
        in_silver = status in target_statuses
        in_gold = status in gold_statuses
        match_status = "Match" if in_bronze and in_silver and in_gold else "Mismatch"

        comparison_result = pd.concat([comparison_result, pd.DataFrame([{
            "ReviewStatus": status,
            "In Bronze": in_bronze,
            "In Silver": in_silver,
            "In Gold": in_gold,
            "Match": match_status
        }])], ignore_index=True)

    return comparison_result


def fetch_rolka_response_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch required columns dynamically, ensuring correct DataFrame structure."""
    from sql_queries.queries import get_column_names_query, get_select_data_query

    # ✅ Columns for Bronze & Silver
    standard_columns = ["RolkaResponseId", "DocumentType", "RejectionNote", "Description", "Category"]

    # ✅ Columns for Gold (uses ResponseKey instead of RolkaResponseId)
    gold_columns = ["ResponseKey", "DocumentType", "RejectionNote", "Description", "Category"]

    # ✅ Choose correct columns based on the database
    required_columns = gold_columns if database_name == "Gold" else standard_columns

    # ✅ Fetch actual column names from the database
    query_columns = get_column_names_query(database_name, schema_name, table_name)
    cursor.execute(query_columns)
    available_columns = [row[0] for row in cursor.fetchall()]

    # ✅ Prepare selected columns list
    selected_columns = []
    for col in required_columns:
        if col in available_columns:
            selected_columns.append(col)
        else:
            print(
                f"⚠️ Warning: Column `{col}` is missing in `{database_name}.{schema_name}.{table_name}`, filling with NULL")
            selected_columns.append(f"NULL AS {col}")  # ✅ Fill missing columns with NULL

    # ✅ Construct SQL query
    query = get_select_data_query(database_name, schema_name, table_name, selected_columns)
    cursor.execute(query)
    results = cursor.fetchall()

    # ✅ Convert results to DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=required_columns)

    # ✅ Debugging
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")

    return df


def compare_rolka_response(conn_source, cursor_source, conn_target, cursor_target, conn_gold, cursor_gold):
    """Compares required columns from Bronze to Silver and Gold using correct join keys."""

    # ✅ Fetch DataFrames
    source_data = fetch_rolka_response_data("Bronze", "trsurd", "RolkaResponse", conn_source, cursor_source)
    target_data = fetch_rolka_response_data("Silver", "clm", "TRSURD_RolkaResponse", conn_target, cursor_target)
    gold_data = fetch_rolka_response_data("Gold", "rolka", "DimRolkaResponse", conn_gold, cursor_gold)

    # ✅ Convert ID columns to string type to avoid mismatches
    source_data["RolkaResponseId"] = source_data["RolkaResponseId"].astype(str)
    target_data["RolkaResponseId"] = target_data["RolkaResponseId"].astype(str)
    gold_data["ResponseKey"] = gold_data["ResponseKey"].astype(str)

    # ✅ Rename columns in Gold dataset
    gold_data.rename(columns={
        "DocumentType": "DocumentType_Gold",
        "RejectionNote": "RejectionNote_Gold",
        "Description": "Description_Gold",
        "Category": "Category_Gold"
    }, inplace=True)

    # ✅ Merge DataFrames (no renaming for Bronze and Silver)
    merged_data = source_data.merge(target_data, on="RolkaResponseId", suffixes=("_Bronze", "_Silver"), how="left")
    merged_data = merged_data.merge(gold_data, left_on="RolkaResponseId", right_on="ResponseKey",
                                    suffixes=("", "_Gold"), how="left")

    # ✅ Drop `ResponseKey` after merging, as it's not needed
    merged_data.drop(columns=["ResponseKey"], inplace=True)

    # ✅ Handle mismatches
    def check_match(row):
        """Ensure all values match across Bronze, Silver, and Gold"""
        match_bronze_silver = (
                row["DocumentType_Bronze"] == row["DocumentType_Silver"] and
                row["RejectionNote_Bronze"] == row["RejectionNote_Silver"] and
                row["Description_Bronze"] == row["Description_Silver"] and
                row["Category_Bronze"] == row["Category_Silver"]
        )

        match_all = (
                match_bronze_silver and
                row["DocumentType_Bronze"] == row["DocumentType_Gold"] and
                row["RejectionNote_Bronze"] == row["RejectionNote_Gold"] and
                row["Description_Bronze"] == row["Description_Gold"] and
                row["Category_Bronze"] == row["Category_Gold"]
        )

        return "Match" if match_all else "Mismatch"

    merged_data["Match"] = merged_data.apply(check_match, axis=1)

    # ✅ Debugging
    print("✅ Comparison Completed Successfully")

    return merged_data


def fetch_idv_status_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch IDVStatusId and IDVStatus columns from the specified database."""
    # Get the query and columns from queries.py
    from sql_queries.queries import get_idv_status_query

    query, columns = get_idv_status_query(database_name, schema_name, table_name, conn, cursor)
    cursor.execute(query)
    results = cursor.fetchall()

    # ✅ Convert results into a DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=columns)

    # ✅ Debugging
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")

    return df


def compare_idv_status(conn_source, cursor_source, conn_target, cursor_target, conn_gold, cursor_gold):
    """Compares IDVStatusId and IDVStatus columns from Bronze, Silver, and Gold tables."""

    # ✅ Fetch DataFrames
    source_data = fetch_idv_status_data("Bronze", "trsurd", "RolkaIDVStatus", conn_source, cursor_source)
    target_data = fetch_idv_status_data("Silver", "clm", "TRSURD_RolkaIDVStatus", conn_target, cursor_target)
    gold_data = fetch_idv_status_data("Gold", "rolka", "DimRolkaIDVStatus", conn_gold, cursor_gold)

    # ✅ Debugging: Print Gold Data before merge
    print("Gold Data before merge:")
    print(gold_data)

    # ✅ Clean Gold data: filter out rows where IDVStatusId is NULL or NaN
    gold_data = gold_data[gold_data["IDVStatusId"].notna()]

    # ✅ Merge DataFrames (on IDVStatusId)
    merged_data = source_data.merge(target_data, on="IDVStatusId", suffixes=("_Bronze", "_Silver"), how="left")
    merged_data = merged_data.merge(gold_data, on="IDVStatusId", suffixes=("", "_Gold"), how="left")

    # ✅ Debugging: Print merged data after merge
    print("Merged Data:")
    print(merged_data)

    # ✅ Handle mismatches by checking the IDVStatus column across all three datasets
    def check_match(row):
        """Ensure IDVStatus matches across all three datasets."""
        bronze_exists = pd.notna(row["IDVStatus_Bronze"])
        silver_exists = pd.notna(row["IDVStatus_Silver"])
        gold_exists = pd.notna(row["IDVStatus"])

        # Check for matches and track the "Exists in" columns
        match_all = (
                row["IDVStatus_Bronze"] == row["IDVStatus_Silver"] == row["IDVStatus"]
        )

        match_status = "Match" if match_all else "Mismatch"

        # Debugging
        print(
            f"Checking match for IDVStatusId: {row['IDVStatusId']}, Bronze: {bronze_exists}, Silver: {silver_exists}, Gold: {gold_exists}, Match: {match_status}")

        return match_status

    merged_data["Match"] = merged_data.apply(check_match, axis=1)

    # ✅ Debugging: Print merged data after applying match logic
    print("Merged Data with Match Status:")
    print(merged_data)

    # ✅ Debugging
    print("✅ Comparison Completed Successfully")

    return merged_data


def fetch_rolka_event_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch required columns dynamically for RolkaEvent comparison."""
    # Get the query and columns from queries.py
    from sql_queries.queries import get_rolka_event_query

    query, columns = get_rolka_event_query(database_name, schema_name, table_name, conn, cursor)
    cursor.execute(query)
    results = cursor.fetchall()

    # ✅ Convert results to DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=columns)

    # ✅ Debugging
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")

    return df


def compare_rolka_event(conn_source, cursor_source, conn_target, cursor_target, conn_gold, cursor_gold):
    """Compares EventId and Event columns from Bronze, Silver, and Gold tables."""

    # ✅ Fetch DataFrames
    source_data = fetch_rolka_event_data("Bronze", "trsurd", "RolkaEvent", conn_source, cursor_source)
    target_data = fetch_rolka_event_data("Silver", "clm", "TRSURD_RolkaEvent", conn_target, cursor_target)
    gold_data = fetch_rolka_event_data("Gold", "rolka", "DimEvent", conn_gold, cursor_gold)

    # ✅ Merge DataFrames (on EventId for Bronze and Silver, and EventKey for Gold)
    merged_data = source_data.merge(target_data, on="EventId", suffixes=("_Bronze", "_Silver"), how="left")
    merged_data = merged_data.merge(gold_data, left_on="EventId", right_on="EventKey", suffixes=("", "_Gold"),
                                    how="left")

    # ✅ Drop EventKey column after merging
    merged_data.drop(columns=["EventKey"], inplace=True)

    # ✅ Handle mismatches by checking the Event column across all three datasets
    def check_match(row):
        """Ensure Event matches across all three datasets."""
        match_all = (
                row["Event_Bronze"] == row["Event_Silver"] == row["Event"]
        )
        return "Match" if match_all else "Mismatch"

    merged_data["Match"] = merged_data.apply(check_match, axis=1)

    # ✅ Debugging
    print("✅ Comparison Completed Successfully")

    return merged_data


def fetch_document_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch required columns dynamically for Document comparison."""
    query, columns = get_document_query(database_name, schema_name, table_name, conn, cursor)
    cursor.execute(query)
    results = cursor.fetchall()

    # Convert results to DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=columns)

    # Debugging: print shape
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")
    return df


def compare_rolka_TRSURDDocument(conn_source, cursor_source, conn_target, cursor_target):
    """Compares DocumentId, CustomerId and DocumentName columns from Bronze and Silver tables."""

    # ✅ Fetch DataFrames
    source_data = fetch_document_data("Bronze", "trsurd", "Document", conn_source, cursor_source)
    target_data = fetch_document_data("Silver", "clm", "TRSURD_Document", conn_target, cursor_target)

    # ✅ Merge DataFrames (on DocumentId and CustomerId)
    merged_data = source_data.merge(target_data, on=["TRSURDDocumentId", "TRSURDCustomerId"],
                                    suffixes=("_Bronze", "_Silver"), how="left")

    # ✅ Handle mismatches by checking the DocumentName column across both datasets
    def check_match(row):
        """Ensure DocumentName matches across both datasets."""
        match_all = (
                row["DocumentName_Bronze"] == row["DocumentName_Silver"]
        )
        return "Match" if match_all else "Mismatch"

    merged_data["Match"] = merged_data.apply(check_match, axis=1)

    # ✅ Debugging
    print("✅ Comparison Completed Successfully")

    return merged_data


def fetch_process_status_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch required columns dynamically for ProcessStatus comparison."""
    query, columns = get_process_status_query(database_name, schema_name, table_name, conn, cursor)
    cursor.execute(query)
    results = cursor.fetchall()

    # Convert results to DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=columns)

    # Debugging
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")
    return df


def compare_process_status(conn_source, cursor_source, conn_target, cursor_target):
    """Compares ProcessStatusId and ProcessStatus columns from Bronze and Silver tables."""

    # ✅ Fetch DataFrames
    source_data = fetch_process_status_data("Bronze", "trsurd", "ProcessStatus", conn_source, cursor_source)
    target_data = fetch_process_status_data("Silver", "clm", "TRSURD_ProcessStatus", conn_target, cursor_target)

    # ✅ Merge DataFrames (on ProcessStatusId)
    merged_data = source_data.merge(target_data, on="TRSURDProcessStatusId", suffixes=("_Bronze", "_Silver"),
                                    how="left")

    # ✅ Handle mismatches by checking the ProcessStatus column across both datasets
    def check_match(row):
        """Ensure ProcessStatus matches across both datasets."""
        match_all = (
                row["ProcessStatus_Bronze"] == row["ProcessStatus_Silver"]
        )
        return "Match" if match_all else "Mismatch"

    merged_data["Match"] = merged_data.apply(check_match, axis=1)

    # ✅ Debugging
    print("✅ Comparison Completed Successfully")

    return merged_data


def fetch_bronze_customer_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch required columns dynamically for Customer table comparison in Bronze."""
    query, columns = get_bronze_customer_query(database_name, schema_name, table_name, conn, cursor)
    cursor.execute(query)
    results = cursor.fetchall()

    # Convert results to DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=columns)

    # Debugging: print shape
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")
    return df


def fetch_silver_customer_data(database_name, schema_name, table_name, conn, cursor):
    """Fetch required columns dynamically for Customer table comparison in Silver."""
    query, columns = get_silver_customer_query(database_name, schema_name, table_name, conn, cursor)
    cursor.execute(query)
    results = cursor.fetchall()

    # Convert results to DataFrame
    structured_data = [list(row) for row in results]
    df = pd.DataFrame(structured_data, columns=columns)

    # Debugging: print shape
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")
    return df


def compare_bronze_to_silver(conn_source, cursor_source, conn_target, cursor_target):
    """Compares Customer data between Bronze and Silver and tracks mismatched columns."""

    # Fetch data from Bronze and Silver tables
    bronze_data = fetch_bronze_customer_data("Bronze", "trsurd", "Customer", conn_source, cursor_source)
    silver_data = fetch_silver_customer_data("Silver", "clm", "TRSURD_Customer", conn_target, cursor_target)

    # Merge DataFrames on 'TRSURDCustomerId'
    merged_data = bronze_data.merge(silver_data, on="TRSURDCustomerId", suffixes=("_Bronze", "_Silver"), how="left")

    # Handle mismatches by checking the columns across both datasets
    def check_match(row):
        """Ensure all fields match between Bronze and Silver tables, and return mismatched columns."""
        mismatched_columns = []
        for col in bronze_data.columns:
            if col != 'TRSURDCustomerId':  # Skip the ID column
                if row[f"{col}_Bronze"] != row[f"{col}_Silver"]:
                    mismatched_columns.append(col)
        return mismatched_columns if mismatched_columns else ["Match"]

    merged_data["Mismatched_Columns"] = merged_data.apply(check_match, axis=1)

    # Determine if there was a mismatch (if mismatched columns are not empty)
    merged_data["Match"] = merged_data["Mismatched_Columns"].apply(lambda x: "Mismatch" if x != ["Match"] else "Match")

    print("✅ Comparison Completed Successfully")

    return merged_data


def compare_dataframes(df1, df2):
    """
        Compare two pandas DataFrames row-wise and return a combined DataFrame
        with a 'Match_Status' column indicating 'Match' or 'Mismatch'.
        """
    if df1.empty or df2.empty:
        status = 'DataFrame is empty' if df1.empty else 'DataFrame is empty'
        combined_df = pd.DataFrame({
            'Match_Status': [status]
        })

    else:
        total_source_records = len(df1)
        total_target_records = len(df2)
        # Concatenate df1 and df2 side by side, with suffixes to distinguish columns
        combined_df = pd.concat([df1.add_suffix('_source'), df2.add_suffix('_target')], axis=1)

        # Compare rows directly without considering column names or index
        combined_df['Match_Status'] = combined_df.apply(
            lambda row: 'Match' if row.iloc[:len(df1.columns)].values.tolist() == row.iloc[
                                                                                  len(df1.columns):].values.tolist() else 'Mismatch',
            axis=1
        )
        combined_df.attrs["total_source_records"] = total_source_records
        combined_df.attrs["total_target_records"] = total_target_records

    return combined_df


def fetch_data_count(conn, cursor, query_function, batch_size=50000):
    """
    Fetch data from the database in batches with None -> 'None' conversion.
    More efficient than row-by-row extend().
    """
    query = query_function()
    cursor.execute(query)
    columns = [column[0] for column in cursor.description]

    dataframes = []
    while True:
        rows = cursor.fetchmany(batch_size)
        if not rows:
            break

        # Vectorized-style conversion: apply once at DataFrame level
        df_batch = pd.DataFrame.from_records(rows, columns=columns)
        df_batch = df_batch.astype(object).where(df_batch.notna(), 'None')
        dataframes.append(df_batch)

    if dataframes:
        return pd.concat(dataframes, ignore_index=True)
    else:
        return pd.DataFrame(columns=columns)


def fetch_order_count(conn, cursor):
    return fetch_data_count(conn, cursor, get_order_count)


def fetch_order_count_prod(conn, cursor):
    return fetch_data_count(conn, cursor, get_order_count_prod)


def fetch_workorder_count(conn, cursor):
    return fetch_data_count(conn, cursor, get_workorder_count)


def fetch_workorder_count_prod(conn, cursor):
    return fetch_data_count(conn, cursor, get_workordder_count_prod)


def fetch_f_order_count(conn, cursor):
    return fetch_data_count(conn, cursor, get_f_orders_count)


def fetch_f_order_count_prod(conn, cursor):
    return fetch_data_count(conn, cursor, get_f_orders_count_prod)


def fetch_spend_data(conn, cursor):
    return fetch_data_count(conn, cursor, get_spend_data)


def fetch_spend_data_prod(conn, cursor):
    return fetch_data_count(conn, cursor, get_spend_data_prod)


def fetch_forecast_data(conn, cursor):
    return fetch_data_count(conn, cursor, get_forecast_data)


def fetch_forecast_data_prod(conn, cursor):
    return fetch_data_count(conn, cursor, get_forecast_data_prod)


def compare_dim_agent(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares Agent data between Silver (source) and Gold (target) tables"""

    # Get the queries from queries.py
    from sql_queries.queries import get_dim_agent_source_query, get_dim_agent_target_query

    # Fetch source data from Silver layer
    source_query = get_dim_agent_source_query()
    cursor_silver.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_silver.fetchall(),
                                            columns=[desc[0] for desc in cursor_silver.description])

    # Fetch target data from Gold layer
    target_query = get_dim_agent_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Merge data on AgentID
    merged_data = source_data.merge(target_data, on='AgentID', how='outer',
                                    suffixes=('_Source', '_Target'))

    # Add comparison columns
    merged_data['Name_Match'] = merged_data['Name_Source'] == merged_data['Name_Target']
    merged_data['Exists_In_Source'] = merged_data['Name_Source'].notna()
    merged_data['Exists_In_Target'] = merged_data['Name_Target'].notna()

    # Determine record status using proper numpy syntax
    conditions = [
        (~merged_data['Exists_In_Source']) & (merged_data['Exists_In_Target']),  # Missing in source
        (merged_data['Exists_In_Source']) & (~merged_data['Exists_In_Target']),  # Missing in target
        (~merged_data['Name_Match']) & (merged_data['Exists_In_Source']) & (merged_data['Exists_In_Target']),
        # Name mismatch
        (merged_data['Name_Match']) & (merged_data['Exists_In_Source']) & (merged_data['Exists_In_Target'])  # Match
    ]

    choices = ['Missing in Source', 'Missing in Target', 'Name Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def compare_dim_asset(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares Asset data between Silver (source) and Gold (target) tables"""

    # Source Data Query (from SF_Asset)
    from sql_queries.queries import get_dim_asset_source_query
    source_query = get_dim_asset_source_query()
    cursor_silver.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_silver.fetchall(),
                                            columns=[desc[0] for desc in cursor_silver.description])

    # Target Data Query (from DimAsset)
    from sql_queries.queries import get_dim_asset_target_query
    target_query = get_dim_asset_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Debugging: Print columns before renaming
    print("Source Data Columns before rename:", source_data.columns)
    print("Target Data Columns before rename:", target_data.columns)

    # Rename the columns to ensure differentiation between source and target data
    source_data.rename(columns={'ProductDescription': 'ProductDescription_Source'}, inplace=True)
    target_data.rename(columns={'ProductDescription': 'ProductDescription_Target'}, inplace=True)

    # Debugging: Print columns after renaming
    print("Source Data Columns after rename:", source_data.columns)
    print("Target Data Columns after rename:", target_data.columns)

    # Merge data on ProductDescription, ensuring suffixes are added to differentiate source and target data
    merged_data = source_data.merge(target_data, how='outer', left_on='ProductDescription_Source',
                                    right_on='ProductDescription_Target')

    # Debugging: print the columns of merged data to check if the suffixes are applied correctly
    print("Merged Data Columns: ", merged_data.columns)

    # Add comparison columns
    merged_data['ProductDescription_Match'] = merged_data['ProductDescription_Source'] == merged_data[
        'ProductDescription_Target']
    merged_data['Exists_In_Source'] = merged_data['ProductDescription_Source'].notna()
    merged_data['Exists_In_Target'] = merged_data['ProductDescription_Target'].notna()

    # Determine record status
    conditions = [
        (~merged_data['Exists_In_Source']) & (merged_data['Exists_In_Target']),  # Missing in source
        (merged_data['Exists_In_Source']) & (~merged_data['Exists_In_Target']),  # Missing in target
        (~merged_data['ProductDescription_Match']) & (merged_data['Exists_In_Source']) & (
            merged_data['Exists_In_Target']),  # ProductDescription mismatch
        (merged_data['ProductDescription_Match']) & (merged_data['Exists_In_Source']) & (
            merged_data['Exists_In_Target'])  # Match
    ]

    choices = ['Missing in Source', 'Missing in Target', 'ProductDescription Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    # Debugging: print the first few rows of merged data to check if it looks correct
    print("Merged Data (first few rows):")
    print(merged_data.head())

    return merged_data


def compare_dim_contact(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares all DimContact data between Source (Silver.clm.SF_Contact) and Target (Gold.rolka.DimContact)"""

    # Source query from Silver.clm.SF_Contact (aligned with stored procedure)
    from sql_queries.queries import get_dim_contact_source_query
    source_query = get_dim_contact_source_query()
    cursor_silver.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_silver.fetchall(),
                                            columns=[desc[0] for desc in cursor_silver.description])

    if source_data.empty:
        print("❌ No data found in Silver.clm.SF_Contact")
        return pd.DataFrame()

    # Target query from Gold.rolka.DimContact
    from sql_queries.queries import get_dim_contact_target_query
    target_query = get_dim_contact_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    if target_data.empty:
        print("❌ No data found in Gold.rolka.DimContact")
        return pd.DataFrame()

    # Rename columns for clarity
    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    # Merge on ContactID (natural key from stored procedure)
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='ContactID_Source', right_on='ContactID_Target')

    # Define match conditions, treating NULL == NULL as a match
    fields = ['UserID', 'Active', 'Certified', 'PostalCode', 'Segment', 'Qualified', 'Type',
              'Deactivated', 'DeactivationReason', 'DeactivationDate', 'Tier']
    for field in fields:
        merged_data[f'{field}_Match'] = (
                (merged_data[f'{field}_Source'] == merged_data[f'{field}_Target']) |
                (merged_data[f'{field}_Source'].isna() & merged_data[f'{field}_Target'].isna())
        )

    # Determine status
    conditions = [
        # Missing in Source
        (merged_data['ContactID_Source'].isna() & merged_data['ContactID_Target'].notna()),
        # Missing in Target
        (merged_data['ContactID_Source'].notna() & merged_data['ContactID_Target'].isna()),
        # Mismatch
        (merged_data['ContactID_Source'].notna() & merged_data['ContactID_Target'].notna() &
         ~merged_data[[f'{field}_Match' for field in fields]].all(axis=1)),
        # Match
        (merged_data['ContactID_Source'].notna() & merged_data['ContactID_Target'].notna() &
         merged_data[[f'{field}_Match' for field in fields]].all(axis=1))
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')  # Use np.select instead of pd.np.select

    return merged_data


def compare_mkt_dim_asset(conn_gold, cursor_gold):
    """Compares Asset data between mktstage.SFData (source) and mkt.DimAsset (target)"""

    # Get the queries from queries.py
    from sql_queries.queries import get_mkt_dim_asset_source_query, get_mkt_dim_asset_target_query

    # Source Data Query (from mktstage.SFData)
    source_query = get_mkt_dim_asset_source_query()
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Target Data Query (from mkt.DimAsset)
    target_query = get_mkt_dim_asset_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Rename columns to differentiate source and target
    source_data.rename(columns={
        'AssetID': 'AssetID_Source',
        'AssetType': 'AssetType_Source',
        'AssetGroup': 'AssetGroup_Source',
        'PairedDate': 'PairedDate_Source'
    }, inplace=True)

    target_data.rename(columns={
        'AssetID': 'AssetID_Target',
        'AssetType': 'AssetType_Target',
        'AssetGroup': 'AssetGroup_Target',
        'PairedDate': 'PairedDate_Target'
    }, inplace=True)

    # Merge data on AssetID
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='AssetID_Source', right_on='AssetID_Target')

    # Updated comparison logic: NULL/NA in both source and target is a match
    conditions = [
        # Records only in target (missing in source)
        (merged_data['AssetID_Source'].isna() & merged_data['AssetID_Target'].notna()),

        # Records only in source (missing in target)
        (merged_data['AssetID_Source'].notna() & merged_data['AssetID_Target'].isna()),

        # Records in both with mismatched data (excluding NULL == NULL as match)
        (merged_data['AssetID_Source'].notna() &
         merged_data['AssetID_Target'].notna() &
         (
                 (merged_data['AssetType_Source'].ne(merged_data['AssetType_Target']) &
                  merged_data['AssetType_Source'].notna() & merged_data['AssetType_Target'].notna()) |
                 (merged_data['AssetGroup_Source'].ne(merged_data['AssetGroup_Target']) &
                  merged_data['AssetGroup_Source'].notna() & merged_data['AssetGroup_Target'].notna()) |
                 (merged_data['PairedDate_Source'].ne(merged_data['PairedDate_Target']) &
                  merged_data['PairedDate_Source'].notna() & merged_data['PairedDate_Target'].notna())
         )),

        # Records matching perfectly (including NULL == NULL)
        (merged_data['AssetID_Source'].notna() &
         merged_data['AssetID_Target'].notna() &
         (
                 (merged_data['AssetType_Source'] == merged_data['AssetType_Target']) |
                 (merged_data['AssetType_Source'].isna() & merged_data['AssetType_Target'].isna())
         ) &
         (
                 (merged_data['AssetGroup_Source'] == merged_data['AssetGroup_Target']) |
                 (merged_data['AssetGroup_Source'].isna() & merged_data['AssetGroup_Target'].isna())
         ) &
         (
                 (merged_data['PairedDate_Source'] == merged_data['PairedDate_Target']) |
                 (merged_data['PairedDate_Source'].isna() & merged_data['PairedDate_Target'].isna())
         ))
    ]

    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def compare_dim_document_status(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares all DimDocumentStatus data between Source (Silver.clm.SF_CustomerDocument) and Target (Gold.rolka.DimDocumentStatus)"""

    # Source query from Silver.clm.SF_CustomerDocument (aligned with stored procedure)
    from sql_queries.queries import get_dim_document_status_source_query
    source_query = get_dim_document_status_source_query()
    cursor_silver.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_silver.fetchall(),
                                            columns=[desc[0] for desc in cursor_silver.description])

    if source_data.empty:
        print("❌ No data found in Silver.clm.SF_CustomerDocument")
        return pd.DataFrame()

    # Target query from Gold.rolka.DimDocumentStatus
    from sql_queries.queries import get_dim_document_status_target_query
    target_query = get_dim_document_status_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    if target_data.empty:
        print("❌ No data found in Gold.rolka.DimDocumentStatus")
        return pd.DataFrame()

    # Rename columns for clarity
    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    # Merge on DocumentStatus (natural key from stored procedure)
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='DocumentStatus_Source', right_on='DocumentStatus_Target')

    # Define match condition, treating NULL == NULL as a match
    merged_data['DocumentStatus_Match'] = (
            (merged_data['DocumentStatus_Source'] == merged_data['DocumentStatus_Target']) |
            (merged_data['DocumentStatus_Source'].isna() & merged_data['DocumentStatus_Target'].isna())
    )

    # Determine status
    conditions = [
        # Missing in Source
        (merged_data['DocumentStatus_Source'].isna() & merged_data['DocumentStatus_Target'].notna()),
        # Missing in Target
        (merged_data['DocumentStatus_Source'].notna() & merged_data['DocumentStatus_Target'].isna()),
        # Mismatch (shouldn’t happen since we’re merging on DocumentStatus, but included for completeness)
        (merged_data['DocumentStatus_Source'].notna() & merged_data['DocumentStatus_Target'].notna() &
         ~merged_data['DocumentStatus_Match']),
        # Match
        (merged_data['DocumentStatus_Source'].notna() & merged_data['DocumentStatus_Target'].notna() &
         merged_data['DocumentStatus_Match'])
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']  # Fixed the typo here
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def compare_fact_document(conn_gold, cursor_gold, comparison_date_key=None, limit=10):
    """
    Compares FactDocument data between source tables and rolka.FactDocument.

    Args:
        conn_gold: Connection to Gold database
        cursor_gold: Cursor for Gold database
        comparison_date_key: DateKey to filter data by (default: None)
        limit: Maximum number of ContactKeys to process (default: 10)

    Returns:
        Dictionary of comparison results, total matches, total mismatches, and mismatched ContactKeys
    """
    from sql_queries.queries import (
        get_fact_document_contact_keys_query,
        get_fact_document_target_query,
        get_fact_document_source_query
    )

    # If comparison_date_key is provided, print it
    if comparison_date_key:
        print(f"🔹 Comparing data for DateKey: {comparison_date_key}")

    # Fetch ContactKeys (LIMITED by parameter unless limit is None)
    query = get_fact_document_contact_keys_query(limit, comparison_date_key)
    cursor_gold.execute(query)
    contact_keys = [row[0] for row in cursor_gold.fetchall()]
    if limit is None:
        print(f"🔹 Processing all {len(contact_keys)} ContactKeys")
    else:
        print(f"🔹 Processing {len(contact_keys)} ContactKeys Only (Limited for Debugging)")

    # Fetch FactDocument Data in Bulk
    query = get_fact_document_target_query(comparison_date_key)
    cursor_gold.execute(query)
    data = cursor_gold.fetchall()
    column_names = [desc[0] for desc in cursor_gold.description]

    print(f"🔍 FactDocument Columns Returned: {column_names}")
    if not data:
        print("⚠️ No data retrieved from FactDocument.")
        return {}, 0, 0, set()

    factdocument_df = pd.DataFrame.from_records(data, columns=column_names)
    print(f"✅ FactDocument DataFrame Shape: {factdocument_df.shape}")

    # Fetch Source Data in Bulk
    query = get_fact_document_source_query(comparison_date_key)
    cursor_gold.execute(query)
    data = cursor_gold.fetchall()
    column_names = [desc[0] for desc in cursor_gold.description]

    print(f"🔍 Source Data Columns Returned: {column_names}")
    if not data:
        print("⚠️ No data retrieved from Source tables.")
        return {}, 0, 0, set()

    source_df = pd.DataFrame.from_records(data, columns=column_names)
    source_df = source_df.where(pd.notnull(source_df), None)
    print(f"✅ Source DataFrame Shape: {source_df.shape}")

    # Filter Source Data for Relevant ContactKeys
    source_df = source_df[source_df["ContactKey"].isin(contact_keys)]

    # Merge Source and Target Data in Bulk
    merged_df = source_df.merge(factdocument_df, on="ContactKey", how="left")

    # Ensure null values are properly handled
    merged_df.fillna({
        "AgentKey_Target": "MISSING",
        "DateKey_Target": "MISSING",
        "DocumentTypeKey_Target": "MISSING",
        "StatusKey_Target": "MISSING"
    }, inplace=True)

    merged_df.fillna({
        "AgentKey_Source": "MISSING",
        "DateKey_Source": "MISSING",
        "DocumentTypeKey_Source": "MISSING",
        "StatusKey_Source": "MISSING"
    }, inplace=True)

    # Add Mismatch Columns for All Fields
    merged_df["AgentKey_Match"] = (
            ((merged_df["AgentKey_Source"] == merged_df["AgentKey_Target"]) &
             (merged_df["AgentKey_Source"] != "MISSING") &
             (merged_df["AgentKey_Target"] != "MISSING"))
            |
            ((merged_df["AgentKey_Source"] == "MISSING") &
             (merged_df["AgentKey_Target"] == "MISSING"))
    )

    merged_df["DateKey_Match"] = (
            ((merged_df["DateKey_Source"] == merged_df["DateKey_Target"]) &
             (merged_df["DateKey_Source"] != "MISSING") &
             (merged_df["DateKey_Target"] != "MISSING"))
            |
            ((merged_df["DateKey_Source"] == "MISSING") &
             (merged_df["DateKey_Target"] == "MISSING"))
    )

    merged_df["DocumentTypeKey_Match"] = (
            ((merged_df["DocumentTypeKey_Source"] == merged_df["DocumentTypeKey_Target"]) &
             (merged_df["DocumentTypeKey_Source"] != "MISSING") &
             (merged_df["DocumentTypeKey_Target"] != "MISSING"))
            |
            ((merged_df["DocumentTypeKey_Source"] == "MISSING") &
             (merged_df["DocumentTypeKey_Target"] == "MISSING"))
    )

    merged_df["StatusKey_Match"] = (
            ((merged_df["StatusKey_Source"] == merged_df["StatusKey_Target"]) &
             (merged_df["StatusKey_Source"] != "MISSING") &
             (merged_df["StatusKey_Target"] != "MISSING"))
            |
            ((merged_df["StatusKey_Source"] == "MISSING") &
             (merged_df["StatusKey_Target"] == "MISSING"))
    )

    # Group by ContactKey and store results
    comparison_results = {}
    total_matches = 0
    total_mismatches = 0
    mismatched_contact_keys = set()

    for contact_key, df in merged_df.groupby("ContactKey"):
        comparison_results[f"ContactKey_{contact_key}"] = df

        # Count matches and mismatches for this ContactKey
        matches = df[
            ["AgentKey_Match", "DateKey_Match", "DocumentTypeKey_Match", "StatusKey_Match"]
        ].all(axis=1).sum()  # Count rows where all fields match

        mismatches = len(df) - matches  # Count rows with at least one mismatch

        if mismatches > 0:
            mismatched_contact_keys.add(contact_key)

        total_matches += matches
        total_mismatches += mismatches

        print(f"🔍 Debug: ContactKey {contact_key} -> Matches: {matches}, Mismatches: {mismatches}")

    # Debugging: Check Final Counts
    print(f"✅ Final Debug: Total Matches: {total_matches}, Total Mismatches: {total_mismatches}")

    return comparison_results, total_matches, total_mismatches, mismatched_contact_keys


def compare_fact_registration(conn_gold, cursor_gold, comparison_date_key=None, limit=10):
    """
    Compares FactRegistration data between source tables and rolka.FactRegistration.

    Args:
        conn_gold: Connection to Gold database
        cursor_gold: Cursor for Gold database
        comparison_date_key: DateKey to filter data by (default: None)
        limit: Maximum number of ContactKeys to process (default: 10)

    Returns:
        Dictionary of comparison results, total matches, total mismatches, and mismatched ContactKeys
    """
    from sql_queries.queries import (
        get_fact_registration_contact_keys_query,
        get_fact_registration_target_query,
        get_fact_registration_source_query
    )

    # If comparison_date_key is provided, print it
    if comparison_date_key:
        print(f"🔹 Comparing data for DateKey: {comparison_date_key}")

    # Fetch ContactKeys (LIMITED by parameter unless limit is None)
    query = get_fact_registration_contact_keys_query(limit, comparison_date_key)
    cursor_gold.execute(query)
    contact_keys = [row[0] for row in cursor_gold.fetchall()]
    if limit is None:
        print(f"🔹 Processing all {len(contact_keys)} ContactKeys")
    else:
        print(f"🔹 Processing {len(contact_keys)} ContactKeys Only (Limited for Debugging)")

    # Fetch FactRegistration Data in Bulk
    query = get_fact_registration_target_query(comparison_date_key)
    cursor_gold.execute(query)
    data = cursor_gold.fetchall()
    column_names = [desc[0] for desc in cursor_gold.description]

    print(f"🔍 FactRegistration Columns Returned: {column_names}")
    if not data:
        print("⚠️ No data retrieved from FactRegistration.")
        return {}, 0, 0, set()

    factregistration_df = pd.DataFrame.from_records(data, columns=column_names)
    print(f"✅ FactRegistration DataFrame Shape: {factregistration_df.shape}")

    # Fetch Source Data in Bulk
    query = get_fact_registration_source_query(comparison_date_key)
    cursor_gold.execute(query)
    data = cursor_gold.fetchall()
    column_names = [desc[0] for desc in cursor_gold.description]

    print(f"🔍 Source Data Columns Returned: {column_names}")
    if not data:
        print("⚠️ No data retrieved from Source tables.")
        return {}, 0, 0, set()

    source_df = pd.DataFrame.from_records(data, columns=column_names)
    source_df = source_df.where(pd.notnull(source_df), None)
    print(f"✅ Source DataFrame Shape: {source_df.shape}")

    # Filter Source Data for Relevant ContactKeys
    source_df = source_df[source_df["ContactKey"].isin(contact_keys)]

    # Merge Source and Target Data in Bulk
    merged_df = source_df.merge(factregistration_df, on="ContactKey", how="left")

    # Ensure null values are properly handled
    merged_df.fillna({
        "AssetKey_Target": "MISSING",
        "DateKey_Target": "MISSING",
        "EventKey_Target": "MISSING",
        "RolkaReviewStatusKey_Target": "MISSING",
        "RolkaIDVStatusKey_Target": "MISSING",
        "AgentKey_Target": "MISSING",
        "RolkaResponseKey_Target": "MISSING"
    }, inplace=True)

    merged_df.fillna({
        "AssetKey_Source": "MISSING",
        "DateKey_Source": "MISSING",
        "EventKey_Source": "MISSING",
        "RolkaReviewStatusKey_Source": "MISSING",
        "RolkaIDVStatusKey_Source": "MISSING",
        "AgentKey_Source": "MISSING",
        "RolkaResponseKey_Source": "MISSING"
    }, inplace=True)

    # Add Mismatch Columns for All Fields
    merged_df["AssetKey_Match"] = (
            ((merged_df["AssetKey_Source"] == merged_df["AssetKey_Target"]) &
             (merged_df["AssetKey_Source"] != "MISSING") &
             (merged_df["AssetKey_Target"] != "MISSING"))
            |
            ((merged_df["AssetKey_Source"] == "MISSING") &
             (merged_df["AssetKey_Target"] == "MISSING"))
    )

    merged_df["DateKey_Match"] = (
            ((merged_df["DateKey_Source"] == merged_df["DateKey_Target"]) &
             (merged_df["DateKey_Source"] != "MISSING") &
             (merged_df["DateKey_Target"] != "MISSING"))
            |
            ((merged_df["DateKey_Source"] == "MISSING") &
             (merged_df["DateKey_Target"] == "MISSING"))
    )

    merged_df["EventKey_Match"] = (
            ((merged_df["EventKey_Source"] == merged_df["EventKey_Target"]) &
             (merged_df["EventKey_Source"] != "MISSING") &
             (merged_df["EventKey_Target"] != "MISSING"))
            |
            ((merged_df["EventKey_Source"] == "MISSING") &
             (merged_df["EventKey_Target"] == "MISSING"))
    )

    merged_df["RolkaReviewStatusKey_Match"] = (
            ((merged_df["RolkaReviewStatusKey_Source"] == merged_df["RolkaReviewStatusKey_Target"]) &
             (merged_df["RolkaReviewStatusKey_Source"] != "MISSING") &
             (merged_df["RolkaReviewStatusKey_Target"] != "MISSING"))
            |
            ((merged_df["RolkaReviewStatusKey_Source"] == "MISSING") &
             (merged_df["RolkaReviewStatusKey_Target"] == "MISSING"))
    )

    merged_df["RolkaIDVStatusKey_Match"] = (
            ((merged_df["RolkaIDVStatusKey_Source"] == merged_df["RolkaIDVStatusKey_Target"]) &
             (merged_df["RolkaIDVStatusKey_Source"] != "MISSING") &
             (merged_df["RolkaIDVStatusKey_Target"] != "MISSING"))
            |
            ((merged_df["RolkaIDVStatusKey_Source"] == "MISSING") &
             (merged_df["RolkaIDVStatusKey_Target"] == "MISSING"))
    )

    merged_df["AgentKey_Match"] = (
            ((merged_df["AgentKey_Source"] == merged_df["AgentKey_Target"]) &
             (merged_df["AgentKey_Source"] != "MISSING") &
             (merged_df["AgentKey_Target"] != "MISSING"))
            |
            ((merged_df["AgentKey_Source"] == "MISSING") &
             (merged_df["AgentKey_Target"] == "MISSING"))
    )

    merged_df["RolkaResponseKey_Match"] = (
            ((merged_df["RolkaResponseKey_Source"] == merged_df["RolkaResponseKey_Target"]) &
             (merged_df["RolkaResponseKey_Source"] != "MISSING") &
             (merged_df["RolkaResponseKey_Target"] != "MISSING"))
            |
            ((merged_df["RolkaResponseKey_Source"] == "MISSING") &
             (merged_df["RolkaResponseKey_Target"] == "MISSING"))
    )

    # Group by ContactKey and store results
    comparison_results = {}
    total_matches = 0
    total_mismatches = 0
    mismatched_contact_keys = set()

    for contact_key, df in merged_df.groupby("ContactKey"):
        comparison_results[f"ContactKey_{contact_key}"] = df

        # Count matches and mismatches for this ContactKey
        matches = df[
            ["AssetKey_Match", "DateKey_Match", "EventKey_Match", "RolkaReviewStatusKey_Match",
             "RolkaIDVStatusKey_Match", "AgentKey_Match", "RolkaResponseKey_Match"]
        ].all(axis=1).sum()  # Count rows where all fields match

        mismatches = len(df) - matches  # Count rows with at least one mismatch

        if mismatches > 0:
            mismatched_contact_keys.add(contact_key)

        total_matches += matches
        total_mismatches += mismatches

        print(f"🔍 Debug: ContactKey {contact_key} -> Matches: {matches}, Mismatches: {mismatches}")

    # Debugging: Check Final Counts
    print(f"✅ Final Debug: Total Matches: {total_matches}, Total Mismatches: {total_mismatches}")

    return comparison_results, total_matches, total_mismatches, mismatched_contact_keys


def compare_fact_usage(conn_gold, cursor_gold, comparison_date_key=None, limit=10):
    """
    Compares FactUsage data between source tables and rolka.FactUsage.

    Args:
        conn_gold: Connection to Gold database
        cursor_gold: Cursor for Gold database
        comparison_date_key: DateKey to filter data by (default: None)
        limit: Maximum number of ContactKeys to process (default: 10)

    Returns:
        Dictionary of comparison results, total matches, total mismatches, and mismatched ContactKeys
    """
    from sql_queries.queries import (
        get_fact_usage_contact_keys_query,
        get_fact_usage_target_query,
        get_fact_usage_source_query
    )

    # If comparison_date_key is provided, print it
    if comparison_date_key:
        print(f"🔹 Comparing data for DateKey: {comparison_date_key}")

    # Fetch ContactKeys (LIMITED by parameter unless limit is None)
    query = get_fact_usage_contact_keys_query(limit, comparison_date_key)
    cursor_gold.execute(query)
    contact_keys = [row[0] for row in cursor_gold.fetchall()]
    if limit is None:
        print(f"🔹 Processing all {len(contact_keys)} ContactKeys")
    else:
        print(f"🔹 Processing {len(contact_keys)} ContactKeys Only (Limited for Debugging)")

    # Fetch FactUsage Data in Bulk
    query = get_fact_usage_target_query(comparison_date_key)
    cursor_gold.execute(query)
    data = cursor_gold.fetchall()
    column_names = [desc[0] for desc in cursor_gold.description]

    print(f"🔍 FactUsage Columns Returned: {column_names}")
    if not data:
        print("⚠️ No data retrieved from FactUsage.")
        return {}, 0, 0, set()

    factusage_df = pd.DataFrame.from_records(data, columns=column_names)
    print(f"✅ FactUsage DataFrame Shape: {factusage_df.shape}")

    # Fetch Source Data in Bulk
    query = get_fact_usage_source_query(comparison_date_key)
    cursor_gold.execute(query)
    data = cursor_gold.fetchall()
    column_names = [desc[0] for desc in cursor_gold.description]

    print(f"🔍 Source Data Columns Returned: {column_names}")
    if not data:
        print("⚠️ No data retrieved from Source tables.")
        return {}, 0, 0, set()

    source_df = pd.DataFrame.from_records(data, columns=column_names)
    source_df = source_df.where(pd.notnull(source_df), None)
    print(f"✅ Source DataFrame Shape: {source_df.shape}")

    # Filter Source Data for Relevant ContactKeys
    source_df = source_df[source_df["ContactKey"].isin(contact_keys)]

    # Merge Source and Target Data in Bulk
    merged_df = source_df.merge(factusage_df, on="ContactKey", how="left")

    # Ensure null values are properly handled
    merged_df.fillna({
        "ProductKey_Target": "MISSING",
        "DateKey_Target": "MISSING",
        "LifetimeBillableMins_Target": "MISSING",
        "TotalLifetimeBillableMins_Target": "MISSING"
    }, inplace=True)

    merged_df.fillna({
        "ProductKey_Source": "MISSING",
        "DateID": "MISSING",
        "LifetimeBillableMins_Source": "MISSING",
        "TotalLifetimeBillableMins_Source": "MISSING"
    }, inplace=True)

    # Add Mismatch Columns for All Fields
    merged_df["ProductKey_Match"] = (
            ((merged_df["ProductKey_Source"] == merged_df["ProductKey_Target"]) &
             (merged_df["ProductKey_Source"] != "MISSING") &
             (merged_df["ProductKey_Target"] != "MISSING"))
            |
            ((merged_df["ProductKey_Source"] == "MISSING") &
             (merged_df["ProductKey_Target"] == "MISSING"))
    )

    merged_df["DateKey_Match"] = (
            ((merged_df["DateID"] == merged_df["DateKey_Target"]) &
             (merged_df["DateID"] != "MISSING") &
             (merged_df["DateKey_Target"] != "MISSING"))
            |
            ((merged_df["DateID"] == "MISSING") &
             (merged_df["DateKey_Target"] == "MISSING"))
    )

    merged_df["LifetimeBillableMins_Match"] = (
            ((merged_df["LifetimeBillableMins_Source"] == merged_df["LifetimeBillableMins_Target"]) &
             (merged_df["LifetimeBillableMins_Source"] != "MISSING") &
             (merged_df["LifetimeBillableMins_Target"] != "MISSING"))
            |
            ((merged_df["LifetimeBillableMins_Source"] == "MISSING") &
             (merged_df["LifetimeBillableMins_Target"] == "MISSING"))
    )

    merged_df["TotalLifetimeBillableMins_Match"] = (
            ((merged_df["TotalLifetimeBillableMins_Source"] == merged_df["TotalLifetimeBillableMins_Target"]) &
             (merged_df["TotalLifetimeBillableMins_Source"] != "MISSING") &
             (merged_df["TotalLifetimeBillableMins_Target"] != "MISSING"))
            |
            ((merged_df["TotalLifetimeBillableMins_Source"] == "MISSING") &
             (merged_df["TotalLifetimeBillableMins_Target"] == "MISSING"))
    )

    # Group by ContactKey and store results
    comparison_results = {}
    total_matches = 0
    total_mismatches = 0
    mismatched_contact_keys = set()

    for contact_key, df in merged_df.groupby("ContactKey"):
        comparison_results[f"ContactKey_{contact_key}"] = df

        # Count matches and mismatches for this ContactKey
        matches = df[
            ["ProductKey_Match", "DateKey_Match", "LifetimeBillableMins_Match", "TotalLifetimeBillableMins_Match"]
        ].all(axis=1).sum()  # Count rows where all fields match

        mismatches = len(df) - matches  # Count rows with at least one mismatch

        if mismatches > 0:
            mismatched_contact_keys.add(contact_key)

        total_matches += matches
        total_mismatches += mismatches

        print(f"🔍 Debug: ContactKey {contact_key} -> Matches: {matches}, Mismatches: {mismatches}")

    # Debugging: Check Final Counts
    print(f"✅ Final Debug: Total Matches: {total_matches}, Total Mismatches: {total_mismatches}")

    return comparison_results, total_matches, total_mismatches, mismatched_contact_keys


def compare_dim_asset_group(conn_gold, cursor_gold):
    """Compares all DimAssetGroup data between Source (mkt.DimAsset) and Target (mkt.DimAssetGroup)"""

    # Get the queries from queries.py
    from sql_queries.queries import get_dim_asset_group_source_query, get_dim_asset_group_target_query

    # Source query from mkt.DimAsset (aligned with stored procedure transformations)
    source_query = get_dim_asset_group_source_query()
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    if source_data.empty:
        print("❌ No data found in mkt.DimAsset")
        return pd.DataFrame()

    # Target query from mkt.DimAssetGroup
    target_query = get_dim_asset_group_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    if target_data.empty:
        print("❌ No data found in mkt.DimAssetGroup")
        return pd.DataFrame()

    # Rename columns for clarity
    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    # Merge on AssetGroupName (natural key from stored procedure)
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='AssetGroupName_Source', right_on='AssetGroupName_Target')

    # Define match conditions, treating NULL == NULL as a match
    merged_data['AssetGroup_Match'] = (
            (merged_data['AssetGroup_Source'] == merged_data['AssetGroup_Target']) |
            (merged_data['AssetGroup_Source'].isna() & merged_data['AssetGroup_Target'].isna())
    )

    # Determine status
    conditions = [
        # Missing in Source
        (merged_data['AssetGroupName_Source'].isna() & merged_data['AssetGroupName_Target'].notna()),
        # Missing in Target
        (merged_data['AssetGroupName_Source'].notna() & merged_data['AssetGroupName_Target'].isna()),
        # Mismatch
        (merged_data['AssetGroupName_Source'].notna() & merged_data['AssetGroupName_Target'].notna() &
         ~merged_data['AssetGroup_Match']),
        # Match
        (merged_data['AssetGroupName_Source'].notna() & merged_data['AssetGroupName_Target'].notna() &
         merged_data['AssetGroup_Match'])
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def fetch_dim_document_type_data(database_name, schema_name, table_name, conn, cursor, is_source=True):
    """Fetch required columns for DimDocumentType comparison."""
    from sql_queries.queries import get_dim_document_type_source_query, get_dim_document_type_target_query

    # Get the appropriate query based on whether this is source or target
    query = get_dim_document_type_source_query() if is_source else get_dim_document_type_target_query()

    cursor.execute(query)
    results = cursor.fetchall()

    # Convert results to DataFrame
    df = pd.DataFrame.from_records(results, columns=[desc[0] for desc in cursor.description])

    # Debugging
    print(f"✅ DataFrame Shape for {database_name}.{schema_name}.{table_name}: {df.shape}")

    if df.empty:
        print(f"❌ No data found in {database_name}.{schema_name}.{table_name}")

    return df


def compare_dim_document_type(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares all DimDocumentType data between Source (Silver.clm.SF_CustomerDocument) and Target (Gold.rolka.DimDocumentType)"""

    # Fetch data from source and target
    source_data = fetch_dim_document_type_data("Silver", "clm", "SF_CustomerDocument", conn_silver, cursor_silver,
                                               is_source=True)
    target_data = fetch_dim_document_type_data("Gold", "rolka", "DimDocumentType", conn_gold, cursor_gold,
                                               is_source=False)

    if source_data.empty or target_data.empty:
        return pd.DataFrame()

    # Rename columns for clarity
    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    # Merge on DocumentType (natural key from stored procedure)
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='DocumentType_Source', right_on='DocumentType_Target')

    # Define match condition, treating NULL == NULL as a match
    merged_data['DocumentType_Match'] = (
            (merged_data['DocumentType_Source'] == merged_data['DocumentType_Target']) |
            (merged_data['DocumentType_Source'].isna() & merged_data['DocumentType_Target'].isna())
    )

    # Determine status
    conditions = [
        # Missing in Source
        (merged_data['DocumentType_Source'].isna() & merged_data['DocumentType_Target'].notna()),
        # Missing in Target
        (merged_data['DocumentType_Source'].notna() & merged_data['DocumentType_Target'].isna()),
        # Mismatch (shouldn’t happen since we’re merging on DocumentType, but included for completeness)
        (merged_data['DocumentType_Source'].notna() & merged_data['DocumentType_Target'].notna() &
         ~merged_data['DocumentType_Match']),
        # Match
        (merged_data['DocumentType_Source'].notna() & merged_data['DocumentType_Target'].notna() &
         merged_data['DocumentType_Match'])
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def compare_dim_product(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares all DimProduct data between Source (Silver.clm.SF_Product2) and Target (Gold.rolka.DimProduct)"""
    from sql_queries.queries import get_dim_product_source_query, get_dim_product_target_query

    # Source query from Silver.clm.SF_Product2 (aligned with stored procedure)
    source_query = get_dim_product_source_query()
    cursor_silver.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_silver.fetchall(),
                                            columns=[desc[0] for desc in cursor_silver.description])

    if source_data.empty:
        print("❌ No data found in Silver.clm.SF_Product2")
        return pd.DataFrame()

    # Target query from Gold.rolka.DimProduct
    target_query = get_dim_product_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    if target_data.empty:
        print("❌ No data found in Gold.rolka.DimProduct")
        return pd.DataFrame()

    # Rename columns for clarity
    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    # Merge on ProductID (natural key from stored procedure)
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='ProductID_Source', right_on='ProductID_Target')

    # Define match conditions, treating NULL == NULL as a match
    fields = ['ProductCode', 'Name', 'Description', 'DeviceTypeCode']
    for field in fields:
        merged_data[f'{field}_Match'] = (
                (merged_data[f'{field}_Source'] == merged_data[f'{field}_Target']) |
                (merged_data[f'{field}_Source'].isna() & merged_data[f'{field}_Target'].isna())
        )

    # Determine status
    conditions = [
        # Missing in Source
        (merged_data['ProductID_Source'].isna() & merged_data['ProductID_Target'].notna()),
        # Missing in Target
        (merged_data['ProductID_Source'].notna() & merged_data['ProductID_Target'].isna()),
        # Mismatch
        (merged_data['ProductID_Source'].notna() & merged_data['ProductID_Target'].notna() &
         ~merged_data[[f'{field}_Match' for field in fields]].all(axis=1)),
        # Match
        (merged_data['ProductID_Source'].notna() & merged_data['ProductID_Target'].notna() &
         merged_data[[f'{field}_Match' for field in fields]].all(axis=1))
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def fetch_dim_transunion_response_source(conn_silver, cursor_silver):
    query = get_dim_transunion_response_source()
    cursor_silver.execute(query)
    source_data = pd.DataFrame.from_records(cursor_silver.fetchall(),
                                            columns=[desc[0] for desc in cursor_silver.description])
    return source_data


def fetch_dim_transunion_response_target(conn_gold, cursor_gold):
    query = get_dim_transunion_response_target()
    cursor_gold.execute(query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    return target_data


def compare_dim_trans_union_response(conn_silver, cursor_silver, conn_gold, cursor_gold):
    """Compares 500 DimTransUnionResponse records, ensuring mismatches are included"""
    source_data = fetch_dim_transunion_response_source(conn_silver, cursor_silver)
    if source_data.empty:
        print("❌ No data found in Silver.clm.SF_TransUnionResponse")
        return pd.DataFrame()

    target_data = fetch_dim_transunion_response_target(conn_gold, cursor_gold)
    if target_data.empty:
        print("❌ No data found in Gold.rolka.DimTransUnionResponse")
        return pd.DataFrame()

    for col in ['RiskCode', 'Name', 'Description', 'Result']:
        source_data[col] = source_data[col].astype(str).str.strip().replace('None', np.nan)
        target_data[col] = target_data[col].astype(str).str.strip().replace('None', np.nan)

    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='TransUnionResponseID_Source', right_on='TransUnionResponseID_Target')

    fields = ['RiskCode', 'Name', 'Description', 'Result']
    for field in fields:
        merged_data[f'{field}_Match'] = (
                (merged_data[f'{field}_Source'] == merged_data[f'{field}_Target']) |
                (merged_data[f'{field}_Source'].isna() & merged_data[f'{field}_Target'].isna())
        )

    conditions = [
        (merged_data['TransUnionResponseID_Source'].isna() & merged_data['TransUnionResponseID_Target'].notna()),
        (merged_data['TransUnionResponseID_Source'].notna() & merged_data['TransUnionResponseID_Target'].isna()),
        (merged_data['TransUnionResponseID_Source'].notna() & merged_data['TransUnionResponseID_Target'].notna() &
         ~merged_data[[f'{field}_Match' for field in fields]].all(axis=1)),
        (merged_data['TransUnionResponseID_Source'].notna() & merged_data['TransUnionResponseID_Target'].notna() &
         merged_data[[f'{field}_Match' for field in fields]].all(axis=1))
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    print(
        f"Compared {len(source_data)} source records and {len(target_data)} target records, resulting in {len(merged_data)} total records")
    print("Status counts:", merged_data['Status'].value_counts().to_dict())
    return merged_data


def compare_fact_lead_values(conn_gold, cursor_gold, comparison_date, comparison_date_key):
    """Compares all FactLead records for a specific date"""
    from sql_queries.queries import get_fact_lead_source_query
    source_query = get_fact_lead_source_query(comparison_date)
    print(f"Executing source query: {source_query}")
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    print(f"Source data rows: {len(source_data)}")
    if '00QPX00001H10id2AB' in source_data['LeadID'].values:
        print("Found 00QPX00001H10id2AB in source data")

    if source_data.empty:
        print("❌ No data found in [mktstage].[SFData] for the specified date")
        return pd.DataFrame()

    from sql_queries.queries import get_fact_lead_target_query
    target_query = get_fact_lead_target_query(comparison_date_key)
    print(f"Executing target query: {target_query}")
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    print(f"Target data rows: {len(target_data)}")
    if '00QPX00001H10id2AB' in target_data['LeadID'].values:
        print("Found 00QPX00001H10id2AB in target data")
    else:
        print("Did NOT find 00QPX00001H10id2AB in target data")

    if target_data.empty:
        print("❌ No data found in [mkt].[FactLead] for the specified date")
        return pd.DataFrame()

    for col in ['LeadDate', 'LeadCampaign', 'ContactID']:
        source_data[col] = source_data[col].astype(str).str.strip().replace('None', np.nan)
    for col in ['LeadDateKey', 'CampaignKey', 'ContactKey']:
        target_data[col] = target_data[col].astype(str).str.strip().replace('None', np.nan)

    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='LeadID_Source', right_on='LeadID_Target')

    debug_row = merged_data[merged_data['LeadID_Source'] == '00QPX00001H10id2AB']
    if not debug_row.empty:
        print("Merged data for 00QPX00001H10id2AB:")
        print(debug_row.to_string())

    fields = [('LeadDate', 'LeadDateKey'), ('LeadCampaign', 'CampaignKey'), ('ContactID', 'ContactKey')]
    for source_field, target_field in fields:
        merged_data[f'{source_field}_Match'] = (
                (merged_data[f'{source_field}_Source'] == merged_data[f'{target_field}_Target']) |
                (merged_data[f'{source_field}_Source'].isna() & merged_data[f'{target_field}_Target'].isna())
        )

    conditions = [
        (merged_data['LeadID_Source'].isna() & merged_data['LeadID_Target'].notna()),
        (merged_data['LeadID_Source'].notna() & merged_data['LeadID_Target'].isna()),
        (merged_data['LeadID_Source'].notna() & merged_data['LeadID_Target'].notna() &
         ~merged_data[[f'{source_field}_Match' for source_field, _ in fields]].all(axis=1)),
        (merged_data['LeadID_Source'].notna() & merged_data['LeadID_Target'].notna() &
         merged_data[[f'{source_field}_Match' for source_field, _ in fields]].all(axis=1))
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    print(
        f"Compared {len(source_data)} source records and {len(target_data)} target records, resulting in {len(merged_data)} total records")
    print("Status counts:", merged_data['Status'].value_counts().to_dict())
    return merged_data


def compare_fact_order_values(conn_gold, cursor_gold, comparison_date, comparison_date_key):
    """Compares all FactOrder records for a specific order date"""
    from sql_queries.queries import get_fact_order_source_query
    source_query = get_fact_order_source_query(comparison_date)
    print(f"Executing source query: {source_query}")
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    print(f"Source data rows: {len(source_data)}")

    if source_data.empty:
        print("❌ No data found in [mktstage].[SFData] for the specified date")
        return pd.DataFrame()

    from sql_queries.queries import get_fact_order_target_query
    target_query = get_fact_order_target_query(comparison_date_key)
    print(f"Executing target query: {target_query}")
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    print(f"Target data rows: {len(target_data)}")

    if target_data.empty:
        print("❌ No data found in [mkt].[FactOrder] for the specified date")
        return pd.DataFrame()

    for col in ['OrderDate', 'LeadDate', 'LeadID', 'AssetID', 'ContactID', 'LeadCampaign']:
        source_data[col] = source_data[col].astype(str).str.strip().replace('None', np.nan)
    for col in ['OrderDateKey', 'LeadDateKey', 'LeadID', 'AssetID', 'ContactID', 'CampaignKey']:
        target_data[col] = target_data[col].astype(str).str.strip().replace('None', np.nan)

    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='OrderID_Source', right_on='OrderID_Target')

    fields = [
        ('OrderDate', 'OrderDateKey'),
        ('LeadDate', 'LeadDateKey'),
        ('LeadID', 'LeadID'),
        ('AssetID', 'AssetID'),
        ('ContactID', 'ContactID'),
        ('LeadCampaign', 'CampaignKey')
    ]
    for source_field, target_field in fields:
        merged_data[f'{source_field}_Match'] = (
                (merged_data[f'{source_field}_Source'] == merged_data[f'{target_field}_Target']) |
                (merged_data[f'{source_field}_Source'].isna() & merged_data[f'{target_field}_Target'].isna())
        )

    conditions = [
        (merged_data['OrderID_Source'].isna() & merged_data['OrderID_Target'].notna()),
        (merged_data['OrderID_Source'].notna() & merged_data['OrderID_Target'].isna()),
        (merged_data['OrderID_Source'].notna() & merged_data['OrderID_Target'].notna() &
         ~merged_data[[f'{source_field}_Match' for source_field, _ in fields]].all(axis=1)),
        (merged_data['OrderID_Source'].notna() & merged_data['OrderID_Target'].notna() &
         merged_data[[f'{source_field}_Match' for source_field, _ in fields]].all(axis=1))
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    print(
        f"Compared {len(source_data)} source records and {len(target_data)} target records, resulting in {len(merged_data)} total records")
    print("Status counts:", merged_data['Status'].value_counts().to_dict())
    return merged_data


def fetch_factworkorder_source_data(conn, cursor):
    return fetch_data_count(conn, cursor, get_factworkorder_source_data)


def fetch_factworkorder_target_data(conn, cursor):
    return fetch_data_count(conn, cursor, get_factworkorder_target_data)


def compare_dataframes_after_sort(df1, df2):
    """
    Compare two pandas DataFrames row-wise after sorting them by a specific column.
    A 'Match_Status' column will be added to indicate 'Match' or 'Mismatch'.

    Parameters:
    df1 (pd.DataFrame): The first DataFrame to compare.
    df2 (pd.DataFrame): The second DataFrame to compare.
    sort_column (str): The column name by which to sort the DataFrames before comparison.

    Returns:
    pd.DataFrame: Combined DataFrame with '_source' and '_target' suffixes and 'Match_Status'.
    """

    if df1.empty or df2.empty:
        # If either dataframe is empty, concatenate them with the 'Mismatch' status
        all_columns = list(set(df1.columns).union(set(df2.columns)))
        df1 = df1.reindex(columns=all_columns).reset_index(drop=True)
        df2 = df2.reindex(columns=all_columns).reset_index(drop=True)
        combined_df = pd.concat([df1.add_suffix('_source'), df2.add_suffix('_target')], axis=1)
        combined_df['Match_Status'] = 'Mismatch'

    else:
        total_source_records = len(df1)
        total_target_records = len(df2)
        common_columns = sorted(set(df1.columns).intersection(set(df2.columns)))
        df1 = df1[common_columns].sort_values(by=common_columns).reset_index(drop=True)
        df2 = df2[common_columns].sort_values(by=common_columns).reset_index(drop=True)

        # Concatenate df1 and df2 side by side with suffixes to distinguish columns
        combined_df = pd.concat([df1.add_suffix('_source'), df2.add_suffix('_target')], axis=1)

        # Vectorized comparison of entire rows
        df1_values = df1.values  # Get the values of df1 as a numpy array
        df2_values = df2.values  # Get the values of df2 as a numpy array

        # Compare the rows: Check if the values in the same row for both DataFrames are equal
        match_status = (df1_values == df2_values).all(axis=1)  # Compare row-wise, column-wise

        # Convert the match_status to a pandas Series to use .map() for 'Match'/'Mismatch' mapping
        combined_df['Match_Status'] = pd.Series(match_status).map({True: 'Match', False: 'Mismatch'})
        combined_df.attrs["total_source_records"] = total_source_records
        combined_df.attrs["total_target_records"] = total_target_records
    return combined_df


def fetch_campaign_count_silver(conn, cursor):
    return fetch_data_count(conn, cursor, get_count_campaign_silver)


def fetch_contact_count_silver(conn, cursor):
    return fetch_data_count(conn, cursor, get_count_contact_silver)


def fetch_contact_count_silver_by_channel(conn, cursor):
    return fetch_data_count(conn, cursor, get_count_contact_silver_by_channel)


def fetch_lead_count_silver_by_subchannel(conn, cursor):
    return fetch_data_count(conn, cursor, get_count_lead_silver_by_subchannel)


def fetch_data_with_column_name(conn, cursor, table_name, column_name):
    query = get_count_with_column_name(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    # Convert None to 'None' for all the rows
    results = [
        tuple(str(x) if x is not None else 'None' for x in row)  # Convert None to the string 'None'
        for row in results
    ]

    # Create DataFrame
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def fetch_data_with_column_name_replace_none_with_unknown(conn, cursor, table_name, column_name):
    query = get_count_with_column_name_replace_none_with_unknown(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    # Convert None to 'None' for all the rows
    results = [
        tuple(str(x) if x is not None else 'Unknown' for x in row)  # Convert None to the string 'None'
        for row in results
    ]

    # Create DataFrame
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def fetch_asset_count_data(table_name, conn, cursor):
    query = get_asset_count_data(table_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    results = [
        tuple(str(x) if x is not None else 'None' for x in row)  # Convert None to the string 'None'
        for row in results
    ]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def fetch_data_by_id(table_name, column_name, conn, cursor):
    query = get_dim_count_by_id(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    data_frame = pd.DataFrame(results, columns=columns)
    print(data_frame)
    return data_frame


def fetch_data_for_lead(table_name, column_name, conn, cursor):
    query = get_count_with_leadDatekey(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    results = [
        tuple(str(x) if x is not None else 'None' for x in row)  # Convert None to the string 'None'
        for row in results
    ]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def fetch_data_for_lead_prod(table_name, conn, cursor):
    query = get_lead_count(table_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    results = [
        tuple(str(x) if x is not None else 'None' for x in row)  # Convert None to the string 'None'
        for row in results
    ]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def fetch_total_count(table_name, conn, cursor):
    query = get_total_count(table_name)
    cursor.execute(query)
    result = cursor.fetchone()
    return result[0] if result else 0


def fetch_datewise_counts(table_name, date_column, conn, cursor):
    query = get_datewise_count_rc(table_name, date_column)
    return pd.read_sql(query, conn)


def fetch_total_factworkorder_source_count(table_name, conn, cursor):
    query = get_factworkorder_total_count(table_name)
    cursor.execute(query)
    result = cursor.fetchone()
    return result[0] if result else 0


def fetch_count_by_date(table_name, date_column, comparison_date, conn, cursor, is_key_column=False):
    query = get_count_by_date(table_name, date_column, comparison_date, is_key_column)
    cursor.execute(query)
    result = cursor.fetchone()
    return result[0] if result else 0


def compare_mkt_dim_campaign(conn_gold, cursor_gold):
    """Compares Campaign data between mktstage.DimCampaign (source) and mkt.DimCampaign (target)"""

    # Get the queries from queries.py
    from sql_queries.queries import get_mkt_dim_campaign_source_query, get_mkt_dim_campaign_target_query

    # Source Data Query (from mktstage.DimCampaign)
    source_query = get_mkt_dim_campaign_source_query()
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Target Data Query (from mkt.DimCampaign)
    target_query = get_mkt_dim_campaign_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Rename columns to differentiate source and target
    source_data.rename(columns={
        'CampaignID': 'CampaignID_Source',
        'CampaignName': 'CampaignName_Source',
        'CampaignDescription': 'CampaignDescription_Source',
        'SubChannel': 'SubChannel_Source',
        'Type': 'CampaignType_Source',
        'SocialMedia': 'SocialMedia_Source',
        'IsActive': 'IsActive_Source',
        'StartDate': 'StartDate_Source',
        'EndDate': 'EndDate_Source',
        'MarketingChannel': 'MarketingChannel_Source',
        'MarketingSubChannel': 'MarketingSubChannel_Source',
        'StationType': 'StationType_Source'
    }, inplace=True)

    target_data.rename(columns={
        'CampaignID': 'CampaignID_Target',
        'CampaignName': 'CampaignName_Target',
        'CampaignDescription': 'CampaignDescription_Target',
        'SubChannel': 'SubChannel_Target',
        'CampaignType': 'CampaignType_Target',
        'SocialMedia': 'SocialMedia_Target',
        'IsActive': 'IsActive_Target',
        'StartDate': 'StartDate_Target',
        'EndDate': 'EndDate_Target',
        'MarketingChannel': 'MarketingChannel_Target',
        'MarketingSubChannel': 'MarketingSubChannel_Target',
        'StationType': 'StationType_Target'
    }, inplace=True)

    # Merge data on CampaignID
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='CampaignID_Source', right_on='CampaignID_Target')

    # Comparison logic: NULL/NA in both source and target is a match
    conditions = [
        # Records only in target (missing in source)
        (merged_data['CampaignID_Source'].isna() & merged_data['CampaignID_Target'].notna()),

        # Records only in source (missing in target)
        (merged_data['CampaignID_Source'].notna() & merged_data['CampaignID_Target'].isna()),

        # Records in both with mismatched data (excluding NULL == NULL as match)
        (merged_data['CampaignID_Source'].notna() &
         merged_data['CampaignID_Target'].notna() &
         (
                 (merged_data['CampaignName_Source'].ne(merged_data['CampaignName_Target']) &
                  merged_data['CampaignName_Source'].notna() & merged_data['CampaignName_Target'].notna()) |
                 (merged_data['CampaignDescription_Source'].ne(merged_data['CampaignDescription_Target']) &
                  merged_data['CampaignDescription_Source'].notna() & merged_data[
                      'CampaignDescription_Target'].notna()) |
                 (merged_data['SubChannel_Source'].ne(merged_data['SubChannel_Target']) &
                  merged_data['SubChannel_Source'].notna() & merged_data['SubChannel_Target'].notna()) |
                 (merged_data['CampaignType_Source'].ne(merged_data['CampaignType_Target']) &
                  merged_data['CampaignType_Source'].notna() & merged_data['CampaignType_Target'].notna()) |
                 (merged_data['SocialMedia_Source'].ne(merged_data['SocialMedia_Target']) &
                  merged_data['SocialMedia_Source'].notna() & merged_data['SocialMedia_Target'].notna()) |
                 (merged_data['IsActive_Source'].ne(merged_data['IsActive_Target']) &
                  merged_data['IsActive_Source'].notna() & merged_data['IsActive_Target'].notna()) |
                 (merged_data['StartDate_Source'].ne(merged_data['StartDate_Target']) &
                  merged_data['StartDate_Source'].notna() & merged_data['StartDate_Target'].notna()) |
                 (merged_data['EndDate_Source'].ne(merged_data['EndDate_Target']) &
                  merged_data['EndDate_Source'].notna() & merged_data['EndDate_Target'].notna()) |
                 (merged_data['MarketingChannel_Source'].ne(merged_data['MarketingChannel_Target']) &
                  merged_data['MarketingChannel_Source'].notna() & merged_data['MarketingChannel_Target'].notna()) |
                 (merged_data['MarketingSubChannel_Source'].ne(merged_data['MarketingSubChannel_Target']) &
                  merged_data['MarketingSubChannel_Source'].notna() & merged_data[
                      'MarketingSubChannel_Target'].notna()) |
                 (merged_data['StationType_Source'].ne(merged_data['StationType_Target']) &
                  merged_data['StationType_Source'].notna() & merged_data['StationType_Target'].notna())
         )),

        # Records matching perfectly (including NULL == NULL)
        (merged_data['CampaignID_Source'].notna() &
         merged_data['CampaignID_Target'].notna() &
         (
                 (merged_data['CampaignName_Source'] == merged_data['CampaignName_Target']) |
                 (merged_data['CampaignName_Source'].isna() & merged_data['CampaignName_Target'].isna())
         ) &
         (
                 (merged_data['CampaignDescription_Source'] == merged_data['CampaignDescription_Target']) |
                 (merged_data['CampaignDescription_Source'].isna() & merged_data['CampaignDescription_Target'].isna())
         ) &
         (
                 (merged_data['SubChannel_Source'] == merged_data['SubChannel_Target']) |
                 (merged_data['SubChannel_Source'].isna() & merged_data['SubChannel_Target'].isna())
         ) &
         (
                 (merged_data['CampaignType_Source'] == merged_data['CampaignType_Target']) |
                 (merged_data['CampaignType_Source'].isna() & merged_data['CampaignType_Target'].isna())
         ) &
         (
                 (merged_data['SocialMedia_Source'] == merged_data['SocialMedia_Target']) |
                 (merged_data['SocialMedia_Source'].isna() & merged_data['SocialMedia_Target'].isna())
         ) &
         (
                 (merged_data['IsActive_Source'] == merged_data['IsActive_Target']) |
                 (merged_data['IsActive_Source'].isna() & merged_data['IsActive_Target'].isna())
         ) &
         (
                 (merged_data['StartDate_Source'] == merged_data['StartDate_Target']) |
                 (merged_data['StartDate_Source'].isna() & merged_data['StartDate_Target'].isna())
         ) &
         (
                 (merged_data['EndDate_Source'] == merged_data['EndDate_Target']) |
                 (merged_data['EndDate_Source'].isna() & merged_data['EndDate_Target'].isna())
         ) &
         (
                 (merged_data['MarketingChannel_Source'] == merged_data['MarketingChannel_Target']) |
                 (merged_data['MarketingChannel_Source'].isna() & merged_data['MarketingChannel_Target'].isna())
         ) &
         (
                 (merged_data['MarketingSubChannel_Source'] == merged_data['MarketingSubChannel_Target']) |
                 (merged_data['MarketingSubChannel_Source'].isna() & merged_data['MarketingSubChannel_Target'].isna())
         ) &
         (
                 (merged_data['StationType_Source'] == merged_data['StationType_Target']) |
                 (merged_data['StationType_Source'].isna() & merged_data['StationType_Target'].isna())
         ))
    ]

    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def compare_mkt_dim_contact(conn_gold, cursor_gold):
    """Compares Contact data between raw source (Silver.clm.SF_Contact and related tables) and mkt.DimContact (target)"""

    # Get the queries from queries.py
    from sql_queries.queries import get_mkt_dim_contact_source_query, get_mkt_dim_contact_target_query

    # Source Data Query (from Silver.clm.SF_Contact, Silver.clm.SF_Lead, mktstage.SFData)
    source_query = get_mkt_dim_contact_source_query()
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Target Data Query (from mkt.DimContact)
    target_query = get_mkt_dim_contact_target_query()
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])

    # Rename columns to differentiate source and target
    source_data.rename(columns={
        'ContactID': 'ContactID_Source',
        'UserID': 'UserID_Source',
        'Active': 'Active_Source',
        'Certified': 'Certified_Source',
        'PostalCode': 'PostalCode_Source',
        'State': 'State_Source',
        'Qualified': 'Qualified_Source',
        'Type': 'Type_Source',
        'Deactivated': 'Deactivated_Source',
        'DeactivationReason': 'DeactivationReason_Source',
        'DeactivationDate': 'DeactivationDate_Source',
        'Channel': 'Channel_Source',
        'PCAOccurance': 'PCAOccurance_Source',
        'PCADate': 'PCADate_Source'
    }, inplace=True)

    target_data.rename(columns={
        'ContactID': 'ContactID_Target',
        'UserID': 'UserID_Target',
        'Active': 'Active_Target',
        'Certified': 'Certified_Target',
        'PostalCode': 'PostalCode_Target',
        'State': 'State_Target',
        'Qualified': 'Qualified_Target',
        'Type': 'Type_Target',
        'Deactivated': 'Deactivated_Target',
        'DeactivationReason': 'DeactivationReason_Target',
        'DeactivationDate': 'DeactivationDate_Target',
        'Channel': 'Channel_Target',
        'PCAOccurance': 'PCAOccurance_Target',
        'PCADate': 'PCADate_Target'
    }, inplace=True)

    # Merge data on ContactID
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='ContactID_Source', right_on='ContactID_Target')

    # Comparison logic: NULL/NA in both source and target is a match
    conditions = [
        # Records only in target (missing in source)
        (merged_data['ContactID_Source'].isna() & merged_data['ContactID_Target'].notna()),

        # Records only in source (missing in target)
        (merged_data['ContactID_Source'].notna() & merged_data['ContactID_Target'].isna()),

        # Records in both with mismatched data (excluding NULL == NULL as match)
        (merged_data['ContactID_Source'].notna() &
         merged_data['ContactID_Target'].notna() &
         (
                 (merged_data['UserID_Source'].ne(merged_data['UserID_Target']) &
                  merged_data['UserID_Source'].notna() & merged_data['UserID_Target'].notna()) |
                 (merged_data['Active_Source'].ne(merged_data['Active_Target']) &
                  merged_data['Active_Source'].notna() & merged_data['Active_Target'].notna()) |
                 (merged_data['Certified_Source'].ne(merged_data['Certified_Target']) &
                  merged_data['Certified_Source'].notna() & merged_data['Certified_Target'].notna()) |
                 (merged_data['PostalCode_Source'].ne(merged_data['PostalCode_Target']) &
                  merged_data['PostalCode_Source'].notna() & merged_data['PostalCode_Target'].notna()) |
                 (merged_data['State_Source'].ne(merged_data['State_Target']) &
                  merged_data['State_Source'].notna() & merged_data['State_Target'].notna()) |
                 (merged_data['Qualified_Source'].ne(merged_data['Qualified_Target']) &
                  merged_data['Qualified_Source'].notna() & merged_data['Qualified_Target'].notna()) |
                 (merged_data['Type_Source'].ne(merged_data['Type_Target']) &
                  merged_data['Type_Source'].notna() & merged_data['Type_Target'].notna()) |
                 (merged_data['Deactivated_Source'].ne(merged_data['Deactivated_Target']) &
                  merged_data['Deactivated_Source'].notna() & merged_data['Deactivated_Target'].notna()) |
                 (merged_data['DeactivationReason_Source'].ne(merged_data['DeactivationReason_Target']) &
                  merged_data['DeactivationReason_Source'].notna() & merged_data['DeactivationReason_Target'].notna()) |
                 (merged_data['DeactivationDate_Source'].ne(merged_data['DeactivationDate_Target']) &
                  merged_data['DeactivationDate_Source'].notna() & merged_data['DeactivationDate_Target'].notna()) |
                 (merged_data['Channel_Source'].ne(merged_data['Channel_Target']) &
                  merged_data['Channel_Source'].notna() & merged_data['Channel_Target'].notna()) |
                 (merged_data['PCAOccurance_Source'].ne(merged_data['PCAOccurance_Target']) &
                  merged_data['PCAOccurance_Source'].notna() & merged_data['PCAOccurance_Target'].notna()) |
                 (merged_data['PCADate_Source'].ne(merged_data['PCADate_Target']) &
                  merged_data['PCADate_Source'].notna() & merged_data['PCADate_Target'].notna())
         )),

        # Records matching perfectly (including NULL == NULL)
        (merged_data['ContactID_Source'].notna() &
         merged_data['ContactID_Target'].notna() &
         (
                 (merged_data['UserID_Source'] == merged_data['UserID_Target']) |
                 (merged_data['UserID_Source'].isna() & merged_data['UserID_Target'].isna())
         ) &
         (
                 (merged_data['Active_Source'] == merged_data['Active_Target']) |
                 (merged_data['Active_Source'].isna() & merged_data['Active_Target'].isna())
         ) &
         (
                 (merged_data['Certified_Source'] == merged_data['Certified_Target']) |
                 (merged_data['Certified_Source'].isna() & merged_data['Certified_Target'].isna())
         ) &
         (
                 (merged_data['PostalCode_Source'] == merged_data['PostalCode_Target']) |
                 (merged_data['PostalCode_Source'].isna() & merged_data['PostalCode_Target'].isna())
         ) &
         (
                 (merged_data['State_Source'] == merged_data['State_Target']) |
                 (merged_data['State_Source'].isna() & merged_data['State_Target'].isna())
         ) &
         (
                 (merged_data['Qualified_Source'] == merged_data['Qualified_Target']) |
                 (merged_data['Qualified_Source'].isna() & merged_data['Qualified_Target'].isna())
         ) &
         (
                 (merged_data['Type_Source'] == merged_data['Type_Target']) |
                 (merged_data['Type_Source'].isna() & merged_data['Type_Target'].isna())
         ) &
         (
                 (merged_data['Deactivated_Source'] == merged_data['Deactivated_Target']) |
                 (merged_data['Deactivated_Source'].isna() & merged_data['Deactivated_Target'].isna())
         ) &
         (
                 (merged_data['DeactivationReason_Source'] == merged_data['DeactivationReason_Target']) |
                 (merged_data['DeactivationReason_Source'].isna() & merged_data['DeactivationReason_Target'].isna())
         ) &
         (
                 (merged_data['DeactivationDate_Source'] == merged_data['DeactivationDate_Target']) |
                 (merged_data['DeactivationDate_Source'].isna() & merged_data['DeactivationDate_Target'].isna())
         ) &
         (
                 (merged_data['Channel_Source'] == merged_data['Channel_Target']) |
                 (merged_data['Channel_Source'].isna() & merged_data['Channel_Target'].isna())
         ) &
         (
                 (merged_data['PCAOccurance_Source'] == merged_data['PCAOccurance_Target']) |
                 (merged_data['PCAOccurance_Source'].isna() & merged_data['PCAOccurance_Target'].isna())
         ) &
         (
                 (merged_data['PCADate_Source'] == merged_data['PCADate_Target']) |
                 (merged_data['PCADate_Source'].isna() & merged_data['PCADate_Target'].isna())
         ))
    ]

    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    return merged_data


def compare_dim_order_values(conn_gold, cursor_gold, comparison_date, comparison_date_key):
    """Compares mkt.DimOrder records for a specific order date"""
    source_query = get_dim_order_source_query(comparison_date)
    print(f"Executing source query: {source_query}")
    cursor_gold.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    print(f"Source data rows: {len(source_data)}")

    if source_data.empty:
        print(f"❌ No data found in [mktstage].[SFData] for date {comparison_date}")
        return pd.DataFrame()

    target_query = get_dim_order_target_query(comparison_date_key)
    print(f"Executing target query: {target_query}")
    cursor_gold.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_gold.fetchall(),
                                            columns=[desc[0] for desc in cursor_gold.description])
    print(f"Target data rows: {len(target_data)}")

    if target_data.empty:
        print(f"❌ No data found in [mkt].[DimOrder] for date key {comparison_date_key}")
        return pd.DataFrame()

    # Clean and standardize data
    columns_to_clean = ['OrderID', 'OrderNumber', 'OrderDate', 'OrderStatus', 'Fulfillment', 'Channel', 'AssetType',
                        'AssetGroup', 'StatusSort']
    for col in columns_to_clean:
        source_data[col] = source_data[col].astype(str).str.strip().replace('None', np.nan)
        target_data[col] = target_data[col].astype(str).str.strip().replace('None', np.nan)

    # Rename columns to differentiate source and target
    source_data = source_data.add_suffix('_Source')
    target_data = target_data.add_suffix('_Target')

    # Merge data
    merged_data = source_data.merge(target_data, how='outer',
                                    left_on='OrderID_Source', right_on='OrderID_Target')

    # Define fields for comparison (excluding audit columns and OrderKey)
    fields = [
        ('OrderNumber', 'OrderNumber'),
        ('OrderDate', 'OrderDate'),
        ('OrderStatus', 'OrderStatus'),
        ('Fulfillment', 'Fulfillment'),
        ('Channel', 'Channel'),
        ('AssetType', 'AssetType'),
        ('AssetGroup', 'AssetGroup'),
        ('StatusSort', 'StatusSort')
    ]
    for source_field, target_field in fields:
        merged_data[f'{source_field}_Match'] = (
                (merged_data[f'{source_field}_Source'] == merged_data[f'{target_field}_Target']) |
                (merged_data[f'{source_field}_Source'].isna() & merged_data[f'{target_field}_Target'].isna())
        )

    # Determine status
    conditions = [
        (merged_data['OrderID_Source'].isna() & merged_data['OrderID_Target'].notna()),
        (merged_data['OrderID_Source'].notna() & merged_data['OrderID_Target'].isna()),
        (merged_data['OrderID_Source'].notna() & merged_data['OrderID_Target'].notna() &
         ~merged_data[[f'{source_field}_Match' for source_field, _ in fields]].all(axis=1)),
        (merged_data['OrderID_Source'].notna() & merged_data['OrderID_Target'].notna() &
         merged_data[[f'{source_field}_Match' for source_field, _ in fields]].all(axis=1))
    ]
    choices = ['Missing in Source', 'Missing in Target', 'Data Mismatch', 'Match']
    match_columns = [(source_field, f'{source_field}_Match') for source_field, _ in fields]

    merged_data['Mismatched_Columns'] = merged_data.apply(
        lambda row: ', '.join(
            [field for field, match_col in match_columns if not row[match_col]]
        ) if row['Status'] == 'Data Mismatch' else '',
        axis=1
    )

    print(
        f"Compared {len(source_data)} source records and {len(target_data)} target records, resulting in {len(merged_data)} total records")
    print("Status counts:", merged_data['Status'].value_counts().to_dict())
    return merged_data


def compare_fact_spend(conn_source, cursor_source, comparison_date, comparison_date_key):
    """Compares FactSpend records for a specific date"""
    # Determine if the date is historical (< 2025-02-01) or current
    comparison_date_obj = datetime.datetime.strptime(comparison_date, "%Y-%m-%d")
    historical_cutoff = datetime.datetime.strptime("2025-02-01", "%Y-%m-%d")
    is_historical = comparison_date_obj < historical_cutoff

    # Target query (from FactSpend)
    target_query = get_fact_spend_target_query(comparison_date_key)
    print(f"Executing target query: {target_query}")
    cursor_source.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_source.fetchall(),
                                            columns=[desc[0] for desc in cursor_source.description])
    print(f"Target data rows: {len(target_data)}")

    if target_data.empty:
        print("❌ No data found in [mkt].[FactSpend] for the specified date")
        return pd.DataFrame()

    # Source query (depends on date)
    if is_historical:
        source_query = get_fact_spend_historical_source_query(comparison_date_key)
        source_table = "Silver.clm.FactSpendHistory"
    else:
        source_query = get_fact_spend_current_source_query(comparison_date_key)
        source_table = "mktstage.SpendCostPerLead"

    print(f"Executing source query: {source_query}")
    cursor_source.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_source.fetchall(),
                                            columns=[desc[0] for desc in cursor_source.description])
    print(f"Source data rows: {len(source_data)}")

    if source_data.empty:
        print(f"❌ No data found in {source_table} for the specified date")
        return pd.DataFrame()

    # Normalize key columns for merging
    for col in ['SpendDateKey', 'CampaignKey']:
        target_data[col] = target_data[col].astype(str).str.strip().replace('None', np.nan)
    for col in ['DateKey', 'CampaignKey']:
        source_data[col] = source_data[col].astype(str).str.strip().replace('None', np.nan)

    target_data = target_data.add_suffix('_Target')
    source_data = source_data.add_suffix('_Source')

    merged_data = target_data.merge(source_data, how='outer',
                                    left_on=['SpendDateKey_Target', 'CampaignKey_Target'],
                                    right_on=['DateKey_Source', 'CampaignKey_Source'])

    # Compare all mappable fields
    fields = [
        ('TotalLeadCost', 'TotalLeadCost'),
        ('TotalOrderCost', 'TotalOrderCost'),
        ('TotalInstallCost', 'TotalInstallCost')
    ]
    for target_field, source_field in fields:
        merged_data[f'{target_field}_Match'] = (
                (merged_data[f'{target_field}_Target'].astype(float) == merged_data[f'{source_field}_Source'].astype(
                    float)) |
                (merged_data[f'{target_field}_Target'].isna() & merged_data[f'{source_field}_Source'].isna())
        )

    # Handle special case for TotalLeadCost (DRTV/Facebook logic if needed)
    # Simplified for now; can be enhanced with DimCampaign/DimDate joins if required
    merged_data['TotalLeadCost_Adjusted_Match'] = merged_data.apply(
        lambda row: _adjust_total_lead_cost_match(row['TotalLeadCost_Target'], row['TotalLeadCost_Source']),
        axis=1
    )

    conditions = [
        (merged_data['SpendDateKey_Target'].isna() & merged_data['DateKey_Source'].notna()),
        (merged_data['SpendDateKey_Target'].notna() & merged_data['DateKey_Source'].isna()),
        (merged_data['SpendDateKey_Target'].notna() & merged_data['DateKey_Source'].notna() &
         ~merged_data[[f'{field}_Match' for field, _ in fields] + ['TotalLeadCost_Adjusted_Match']].all(axis=1)),
        (merged_data['SpendDateKey_Target'].notna() & merged_data['DateKey_Source'].notna() &
         merged_data[[f'{field}_Match' for field, _ in fields] + ['TotalLeadCost_Adjusted_Match']].all(axis=1))
    ]
    choices = ['Missing in Target', 'Missing in Source', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    print(f"Compared {len(target_data)} target records and {len(source_data)} source records, "
          f"resulting in {len(merged_data)} total records")
    print("Status counts:", merged_data['Status'].value_counts().to_dict())
    return merged_data


def _adjust_total_lead_cost_match(target_value, source_value):
    """Adjust TotalLeadCost match based on DRTV/Facebook logic from stored procedure"""
    if pd.isna(target_value) or pd.isna(source_value):
        return True  # Treat NULLs as matching
    # Simplified logic due to missing MarketingChannel/SubChannel; use tolerance for decimal precision
    return abs(float(target_value) - float(source_value)) < 0.01


def compare_fact_forecast(conn_source, cursor_source, comparison_date, comparison_date_key):
    """Compares FactForecast records for a specific date"""
    # Target query (from FactForecast)
    target_query = get_fact_forecast_target_query(comparison_date_key)
    print(f"Executing target query: {target_query}")
    cursor_source.execute(target_query)
    target_data = pd.DataFrame.from_records(cursor_source.fetchall(),
                                            columns=[desc[0] for desc in cursor_source.description])
    print(f"Target data rows: {len(target_data)}")

    if target_data.empty:
        print("❌ No data found in [mkt].[FactForecast] for the specified date")
        return pd.DataFrame()

    # Source query (from MDS_MarketingBudget with transformations)
    source_query = get_fact_forecast_source_query(comparison_date_key)
    print(f"Executing source query: {source_query}")
    cursor_source.execute(source_query)
    source_data = pd.DataFrame.from_records(cursor_source.fetchall(),
                                            columns=[desc[0] for desc in cursor_source.description])
    print(f"Source data rows: {len(source_data)}")

    if source_data.empty:
        print("❌ No data found in Silver.[clm].[MDS_MarketingBudget] for the specified date")
        return pd.DataFrame()

    # Normalize key columns for merging
    for col in ['ForecastDateKey', 'CampaignKey']:
        target_data[col] = target_data[col].astype(str).str.strip().replace('None', np.nan)
    for col in ['DateID', 'CampaignKey']:
        source_data[col] = source_data[col].astype(str).str.strip().replace('None', np.nan)

    target_data = target_data.add_suffix('_Target')
    source_data = source_data.add_suffix('_Source')

    merged_data = target_data.merge(source_data, how='outer',
                                    left_on=['ForecastDateKey_Target', 'CampaignKey_Target'],
                                    right_on=['DateID_Source', 'CampaignKey_Source'])

    # Compare all mappable fields
    fields = [
        ('ForecastAmount', 'ForecastAmount'),
        ('ForecastCostPerLead', 'ForecastCostPerLead'),
        ('ForecastLeads', 'ForecastLeads'),
        ('ForecastCostPerOrder', 'ForecastCostPerOrder'),
        ('ForecastOrders', 'ForecastOrders')
    ]
    for target_field, source_field in fields:
        merged_data[f'{target_field}_Match'] = (
                (merged_data[f'{target_field}_Target'].astype(float) == merged_data[f'{source_field}_Source'].astype(
                    float)) |
                (merged_data[f'{target_field}_Target'].isna() & merged_data[f'{source_field}_Source'].isna())
        )

    # Handle ForecastLeadstoOrders (derived column) with floor rounding
    merged_data['ForecastLeadstoOrders_Match'] = merged_data.apply(
        lambda row: _adjust_forecast_leadsto_orders_match(row['ForecastLeadstoOrders_Target'],
                                                          row['ForecastLeads_Source'], row['ForecastOrders_Source']),
        axis=1
    )

    conditions = [
        (merged_data['ForecastDateKey_Target'].isna() & merged_data['DateID_Source'].notna()),
        (merged_data['ForecastDateKey_Target'].notna() & merged_data['DateID_Source'].isna()),
        (merged_data['ForecastDateKey_Target'].notna() & merged_data['DateID_Source'].notna() &
         ~merged_data[[f'{field}_Match' for field, _ in fields] + ['ForecastLeadstoOrders_Match']].all(axis=1)),
        (merged_data['ForecastDateKey_Target'].notna() & merged_data['DateID_Source'].notna() &
         merged_data[[f'{field}_Match' for field, _ in fields] + ['ForecastLeadstoOrders_Match']].all(axis=1))
    ]
    choices = ['Missing in Target', 'Missing in Source', 'Data Mismatch', 'Match']
    merged_data['Status'] = np.select(conditions, choices, default='Unknown')

    print(f"Compared {len(target_data)} target records and {len(source_data)} source records, "
          f"resulting in {len(merged_data)} total records")
    print("Status counts:", merged_data['Status'].value_counts().to_dict())
    return merged_data


def _adjust_forecast_leadsto_orders_match(target_value, source_leads, source_orders):
    """Adjust ForecastLeadstoOrders match based on derived logic from stored procedure with floor rounding"""
    if pd.isna(target_value) or pd.isna(source_leads) or pd.isna(source_orders):
        return True  # Treat NULLs as matching
    if float(source_orders) == 0:
        return float(target_value) == 0
    expected_value = float(source_leads) / float(source_orders)
    rounded_expected = np.floor(expected_value)  # Use floor to match target integer


def fetch_full_data_from_table(table_name, conn, cursor):
    query = get_select_full_data(table_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    results = [
        tuple(str(x) if x is not None else 'None' for x in row)  # Convert None to the string 'None'
        for row in results
    ]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def compare_dataframes_rowwise_ignore_index(df1, df2):
    """
    Compare two pandas DataFrames row-wise, ignoring index, order, and shape differences.
    A 'Match_Status' column will indicate 'Match' or 'Mismatch' for each row pair.

    Parameters:
    df1 (pd.DataFrame): The first DataFrame to compare.
    df2 (pd.DataFrame): The second DataFrame to compare.

    Returns:
    pd.DataFrame: Combined DataFrame with '_source' and '_target' suffixes and 'Match_Status'.
    """
    total_source_records = len(df1)
    total_target_records = len(df2)
    # Union of all columns from both DataFrames
    all_columns = sorted(set(df1.columns).union(set(df2.columns)))

    # Align columns and fill missing ones with NaN
    df1 = df1.reindex(columns=all_columns).reset_index(drop=True)
    df2 = df2.reindex(columns=all_columns).reset_index(drop=True)

    # Convert df2 rows to a set of tuples for efficient lookup
    df2_tuples = set(tuple(row) for row in df2.to_numpy())

    # Determine match status for each row in df1
    match_flags = []
    for row in df1.to_numpy():
        match_flags.append('Match' if tuple(row) in df2_tuples else 'Mismatch')

    # Build the result DataFrame
    df1_result = df1.copy().add_suffix('_source')
    df1_result['Match_Status'] = match_flags

    # Optional: Add matching target rows for context (pad if needed)
    df2_display = df2.copy().add_suffix('_target')
    if len(df2_display) < len(df1_result):
        padding = pd.DataFrame([[None] * len(df2_display.columns)] * (len(df1_result) - len(df2_display)),
                               columns=df2_display.columns)
        df2_display = pd.concat([df2_display, padding], ignore_index=True)

    combined_df = pd.concat([df1_result, df2_display], axis=1)
    combined_df.attrs["total_source_records"] = total_source_records
    combined_df.attrs["total_target_records"] = total_target_records
    return combined_df


def fetch_data_days_ago_from_table(table_name, column_name, days_ago, conn, cursor):
    try:
        days_ago = int(days_ago)
    except ValueError:
        raise ValueError(f"'days_ago' must be an integer, got: {days_ago}")

    # Get the date N days ago (as a Python date object)
    date_value = (datetime.datetime.now() - datetime.timedelta(days=days_ago)).date()

    # Correct use of parameterized query — DO NOT interpolate date into the SQL string!
    query = f"SELECT * FROM {table_name} WHERE cast({column_name} as date) = ?"
    cursor.execute(query, date_value)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]
    results = [
        tuple(str(x) if x is not None else 'None' for x in row)  # Convert None to the string 'None'
        for row in results
    ]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def compare_dataframes_after_sort_by_Id(df1, df2):
    """
    Compare two pandas DataFrames row-wise by matching the first column as a key.
    Sorts both DataFrames by that key. Keeps first column duplicated in its original position,
    and maintains the original column order in the final DataFrame.
    """
    if df1.empty or df2.empty:
        status = 'DataFrame is empty' if df1.empty else 'DataFrame is empty'
        combined_df = pd.DataFrame({
            'Match_Status': [status]
        })
    total_source_records = len(df1)
    total_target_records = len(df2)
    # Identify the key (first column)
    key_column = df1.columns[0]

    # Sort both DataFrames by the key
    df1_sorted = df1.sort_values(by=key_column).reset_index(drop=True)
    df2_sorted = df2.sort_values(by=key_column).reset_index(drop=True)

    # Save column order for source and target with suffixes
    source_cols_order = [col + '_source' for col in df1.columns]
    target_cols_order = [col + '_target' for col in df2.columns]

    # Set key as index for joining
    df1_indexed = df1_sorted.set_index(key_column)
    df2_indexed = df2_sorted.set_index(key_column)

    # Join on the key
    joined = df1_indexed.join(df2_indexed, how='outer', lsuffix='_source', rsuffix='_target')

    # Reset index to bring key back
    joined.reset_index(inplace=True)

    # Replace the original key column (which appears only once) with both source and target versions
    joined[f'{key_column}_source'] = df1.set_index(key_column).reindex(joined[key_column]).reset_index().get(key_column)
    joined[f'{key_column}_target'] = df2.set_index(key_column).reindex(joined[key_column]).reset_index().get(key_column)

    # Drop the single key column (not suffixed)
    joined.drop(columns=[key_column], inplace=True)

    # Compare row values
    def row_match(row):
        for s_col in source_cols_order:
            t_col = s_col.replace('_source', '_target')
            if s_col not in row or t_col not in row:
                continue
            if pd.isnull(row[s_col]) and pd.isnull(row[t_col]):
                continue
            if row[s_col] != row[t_col]:
                return 'Mismatch'
        return 'Match'

    joined['Match_Status'] = joined.apply(row_match, axis=1)

    # Reorder to preserve original layout
    ordered_columns = source_cols_order + target_cols_order + ['Match_Status']
    combined_df = joined[ordered_columns]
    combined_df.attrs["total_source_records"] = total_source_records
    combined_df.attrs["total_target_records"] = total_target_records
    return combined_df


def compare_alorica_reconciliation(conn_source, cursor_source, conn_target, cursor_target):
    columns = [
        'UCID', 'BCD_EMPID', 'BCD_CALL_END', 'TIME_OF_CALL', 'BCD_CALL_DURATION1',
        'BCD_DISPOSITION', 'BCD_TFN', 'BCD_SOURCE_CODE', 'BCD_ANI', 'BCD_CALLER_FNAME',
        'BCD_CALLER_LNAME', 'BCD_CALLER_ADDR1', 'BCD_CALLER_ADDR2', 'BCD_CALLER_CITY',
        'BCD_EMAIL', 'English_Read___Speak', 'Hearing_Loss', 'Repeat_on_the_phone',
        'Internet_Service', 'Internet_Provider', 'Home_Landline', 'Cell_Phone___Home_Phone',
        'Cell_Phone', 'Appt_Time', 'Else_Hearing_Loss', 'Service_Type', 'Outcome_Code', 'FileName'
    ]

    # Fetch source
    cursor_source.execute(get_alorica_source_query())
    source_data = pd.DataFrame.from_records(cursor_source.fetchall(), columns=columns)
    print(f"Source data rows: {len(source_data)}")

    if source_data.empty:
        print("❌ No data found in source.")
        return pd.DataFrame()

    # Fetch target
    cursor_target.execute(get_alorica_target_query())
    target_data = pd.DataFrame.from_records(cursor_target.fetchall(), columns=columns)
    print(f"Target data rows: {len(target_data)}")

    if target_data.empty:
        print("❌ No data found in target.")
        return pd.DataFrame()

    # Clean and standardize
    for col in columns:
        source_data[col] = source_data[col].astype(str).replace(['nan', 'none', 'null', ''], 'N/A')
        target_data[col] = target_data[col].astype(str).replace(['nan', 'none', 'null', ''], 'N/A')

    # Align by position
    max_len = max(len(source_data), len(target_data))
    source_data = source_data.reindex(range(max_len)).fillna("N/A")
    target_data = target_data.reindex(range(max_len)).fillna("N/A")

    # Prepare combined result
    combined = pd.DataFrame()
    for col in columns:
        combined[f'{col}_Source'] = source_data[col]
        combined[f'{col}_Target'] = target_data[col]
        combined[f'{col}_Match'] = (source_data[col] == target_data[col]) | (
                (source_data[col] == "N/A") & (target_data[col] == "N/A")
        )

    # Status
    all_match_cols = [f'{col}_Match' for col in columns]
    combined['Status'] = np.where(
        combined[all_match_cols].all(axis=1), 'Match', 'Data Mismatch'
    )

    # Mismatched Columns
    combined['Mismatched_Columns'] = combined.apply(
        lambda row: ', '.join([col for col in columns if not row[f'{col}_Match']]),
        axis=1
    )
    combined['RowIndex'] = combined.index + 1  # for better tracking

    print(f"Compared {len(source_data)} rows positionally.")
    print("Status counts:", combined['Status'].value_counts().to_dict())

    return combined


def fetch_asset_billing_data_source(conn, cursor, date):
    return fetch_data_count(conn, cursor, lambda: get_asset_data_datewise_source(date))


def fetch_asset_billing_data_bronze(conn, cursor, date):
    return fetch_data_count(conn, cursor, lambda: get_asset_data_datewise_bronze(date))


def fetch_contact_billing_data_source(conn, cursor, date):
    return fetch_data_count(conn, cursor, lambda: get_contact_data_datewise_source(date))


def fetch_contact_billing_data_bronze(conn, cursor, date):
    return fetch_data_count(conn, cursor, lambda: get_contact_data_datewise_bronze(date))


def fetch_id_data_source(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_id_data_source(table_name, date))


def fetch_id_data_target(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_id_data_target(table_name, date))


def fetch_contact_id_data_source(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_contact_id_data_source(table_name, date))


def fetch_contact_id_data_target(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_contact_id_data_target(table_name, date))


def fetch_address_id_data_source(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_address_id_data_source(table_name, date))


def fetch_address_id_data_target(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_address_id_data_target(table_name, date))


def fetch_recordtype_id_data_source(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_recordtype_id_data_source(table_name, date))


def fetch_recordtype_id_data_target(conn, cursor, table_name, date):
    return fetch_data_count(conn, cursor, lambda: get_recordtype_id_data_target(table_name, date))


def fetch_fieldwise_data_source(conn, cursor, table_name, column_name):
    return fetch_data_count(conn, cursor, lambda: get_fieldwise_count_source(table_name, column_name))


def fetch_fieldwise_data_target(conn, cursor, table_name, column_name):
    return fetch_data_count(conn, cursor, lambda: get_fieldwise_count_target(table_name, column_name))


def fetch_calltype_data_source(conn, cursor):
    return fetch_data_count(conn, cursor, get_calltype_data_source_query)


def fetch_calltype_data_target(conn, cursor):
    return fetch_data_count(conn, cursor, get_calltype_data_target_query)


def fetch_lastmodifiedDatewise_count(conn, cursor, table_name, column_name):
    return fetch_data_count(conn, cursor, lambda: get_lastmodifieddatewise_count(table_name, column_name))


def normalize_column(series: pd.Series) -> pd.Series:
    """
    Vectorized normalization of a column:
    - Converts '1','true','yes' to True
    - Converts '0','false','no' to False
    - Converts 'nan','null','none','' to NaN
    """
    # Convert to string safely, but keep real NaN
    s = series.astype(str).str.strip().str.lower()
    s = s.where(~series.isna(), np.nan)

    replacements = {
        "nan": np.nan, "null": np.nan, "none": np.nan, "": np.nan,
        # "1": True, "true": True, "yes": True,
        # "0": False, "false": False, "no": False
    }
    return s.replace(replacements)

def convert_column(series: pd.Series) -> pd.Series:
    """
    Vectorized type conversion for entire column:
    - Apply normalize_column first
    - Convert to boolean or datetime where appropriate
    - No numeric conversion (all numbers stay as strings unless date-like)
    - Default: lowercase string
    """
    normed = normalize_column(series)

    # If boolean-like
    if normed.dropna().isin([True, False]).all():
        return normed

    # ---- Stricter datetime detection ----
    # Only try datetime if any value looks like a date (contains '-', '/', ':' or space)
    if normed.dropna().str.contains(r"[-/:\s]").any():
        dt = pd.to_datetime(normed, errors="coerce")
        if dt.notna().mean() > 0.8:  # mostly valid dates
            return dt

    # ---- Default string ----
    return normed.astype(str).str.strip().str.lower().replace("nan", np.nan)


def compare_dataframes_key_columns(df1, df2, key_columns=None):
    """
    Compare two DataFrames with optional key alignment.
    - Preserves duplicates in key columns by adding a temporary merge ID
    - Normalizes & converts values (boolean, datetime, numeric, string)
    - Marks rows missing in source/target
    - Returns result with Match_Status and Mismatched_Columns
    - Keeps all _source and _target columns intact
    - Non-key columns appear as pairs: col_source, col_target
    - Replaces NaT/NaN with blank for reporting
    """

    # Work on copies to avoid modifying original data
    df1, df2 = df1.copy(), df2.copy()

    if key_columns:
        if isinstance(key_columns, str):
            key_columns = [col.strip() for col in key_columns.split(",")]

        # Convert all columns before merge
        for col in df1.columns:
            df1[col] = convert_column(df1[col])
        for col in df2.columns:
            df2[col] = convert_column(df2[col])

        # Add helper ID to preserve duplicate rows within same keys
        df1["_merge_id"] = df1.groupby(key_columns).cumcount()
        df2["_merge_id"] = df2.groupby(key_columns).cumcount()

        # Merge including merge_id
        merge_keys = key_columns + ["_merge_id"]
        merged = pd.merge(
            df1, df2,
            on=merge_keys,
            how="outer",
            suffixes=("_source", "_target"),
            indicator=True
        )

        # Drop helper column
        merged = merged.drop(columns=["_merge_id"])

        # Non-key columns for comparison
        non_key_cols = [col for col in df1.columns if col not in key_columns and col != "_merge_id"]

        mismatched_cols, match_status = [], []

        for _, row in merged.iterrows():
            if row["_merge"] == "left_only":
                mismatched_cols.append([])
                match_status.append("Missing in Target")
            elif row["_merge"] == "right_only":
                mismatched_cols.append([])
                match_status.append("Missing in Source")
            else:
                diffs = []
                for col in non_key_cols:
                    val1, val2 = row[col + "_source"], row[col + "_target"]
                    if not ((pd.isna(val1) and pd.isna(val2)) or (val1 == val2)):
                        diffs.append(col)
                mismatched_cols.append(diffs)
                match_status.append("Match" if not diffs else "Mismatch")

        merged["Match_Status"] = match_status
        merged["Mismatched_Columns"] = mismatched_cols

        # Build column order
        ordered_cols = key_columns + ["Match_Status", "Mismatched_Columns"]
        for col in non_key_cols:
            ordered_cols.append(col + "_source")
            ordered_cols.append(col + "_target")

        result_df = merged[ordered_cols]

    else:
        # Fallback: row-by-row compare if no key columns
        all_columns = sorted(set(df1.columns).intersection(set(df2.columns)))
        all_idx = pd.RangeIndex(start=0, stop=max(len(df1), len(df2)))
        df1_aligned, df2_aligned = df1.reindex(all_idx), df2.reindex(all_idx)

        for col in all_columns:
            df1_aligned[col] = convert_column(df1_aligned[col])
            df2_aligned[col] = convert_column(df2_aligned[col])

        mismatched_cols, match_status = [], []

        for i in all_idx:
            row1, row2 = df1_aligned.loc[i], df2_aligned.loc[i]
            if row1.isna().all() and not row2.isna().all():
                mismatched_cols.append([])
                match_status.append("Missing in Source")
            elif row2.isna().all() and not row1.isna().all():
                mismatched_cols.append([])
                match_status.append("Missing in Target")
            else:
                diffs = [col for col in all_columns if not (pd.isna(row1[col]) and pd.isna(row2[col]))]
                mismatches = [col for col in diffs if not (row1[col] == row2[col] or (pd.isna(row1[col]) and pd.isna(row2[col])))]
                mismatched_cols.append(mismatches)
                match_status.append("Match" if not mismatches else "Mismatch")

        result_df = pd.DataFrame({
            "Row": list(all_idx),
            "Match_Status": match_status,
            "Mismatched_Columns": mismatched_cols
        })

        for col in all_columns:
            result_df[col + "_source"] = df1_aligned[col].values
            result_df[col + "_target"] = df2_aligned[col].values

        ordered_cols = ["Row", "Match_Status", "Mismatched_Columns"]
        for col in all_columns:
            ordered_cols.append(col + "_source")
            ordered_cols.append(col + "_target")
        result_df = result_df[ordered_cols]

    # Replace NaT/NaN with blank for reporting
    for col in result_df.columns:
        if pd.api.types.is_datetime64_any_dtype(result_df[col]):
            result_df[col] = result_df[col].dt.strftime("%Y-%m-%d")
            result_df[col] = result_df[col].fillna("")
        else:
            result_df[col] = result_df[col].fillna("")

    # Attach metadata
    result_df.attrs["total_source_records"] = len(df1)
    result_df.attrs["total_target_records"] = len(df2)

    return result_df


def fetch_sf_recordtype_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_recordtype_data(table_name))


def fetch_sf_asset_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_asset_data(table_name))


def fetch_sf_datewise_data(table_name, column_name, conn, cursor, timezone_conversion=False):
    if timezone_conversion:
        query = get_sf_datewise_count_utc_to_pst(table_name, column_name)
    else:
        query = get_sf_datewise_count(table_name, column_name)
    cursor.execute(query)
    results = cursor.fetchall()
    results = [
        (
            count,
            date.strftime('%Y-%m-%d') if isinstance(date, datetime.date) else date
        )
        for count, date in results
    ]
    columns = [column[0] for column in cursor.description]
    data_frame = pd.DataFrame(results, columns=columns)
    return data_frame


def fetch_sf_history_datewise_target(conn, cursor, table_name, column_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_history_datewise_target(table_name, column_name))


def fetch_sf_assethistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_assethistory_data(table_name))


def fetch_sf_contacthistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_contacthistory_data(table_name))


def fetch_sf_contacthistory_data_target(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_contacthistory_data_target(table_name))


def fetch_sf_contact_data(conn, cursor, table_name):
    query = get_sf_contact_data(table_name)
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [column[0] for column in cursor.description]

    results = [
        tuple(str(x) if x is not None else 'None' for x in row)
        for row in results
    ]

    data_frame = pd.DataFrame(results, columns=columns)

    def convert_boolean_string(value):
        if value == 'True':
            return 1
        elif value == 'False':
            return 0
        else:
            return None

    for col in ['Active__c', 'Deactivated__c', 'Qualified__c']:
        if col in data_frame.columns:
            data_frame[col] = data_frame[col].apply(convert_boolean_string)

    return data_frame


def fetch_refAreaCode_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refAreaCode_data(table_name))


def fetch_refCountryCode_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refCountryCode_data(table_name))


def fetch_refEmailGroup_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refEmailGroup_data(table_name))


def fetch_refEmployeePhoneNumber_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refEmployeePhoneNumber_data(table_name))


def fetch_refExternalIPAddress_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refExternalIPAddress_data(table_name))


def fetch_refInternalUserFilter_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refInternalUserFilter_data(table_name))


def fetch_refInternationalCallCodes_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refInternationalCallCodes_data(table_name))


def fetch_refInternationalTollFree_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refInternationalTollFree_data(table_name))


def fetch_refInternalIPAddress_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refInternalIPAddress_data(table_name))


def fetch_refNumberFilter_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refNumberFilter_data(table_name))


def fetch_refReverseFilter_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refReverseFilter_data(table_name))


def fetch_refUserFilter_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refUserFilter_data(table_name))


def fetch_refUserInfo_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refUserInfo_data(table_name))


def fetch_refEmailAddress_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refEmailAddress_data(table_name))


def fetch_refProblemReport_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_refProblemReport_data(table_name))


def fetch_RingCentral_AbandonSkill_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AbandonSkill_data(table_name))


def fetch_RingCentral_AgentSkills_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AgentSkills_data(table_name))


def fetch_RingCentral_AgentStateLog_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AgentStateLog_data(table_name))


def fetch_RingCentral_AgentSummary_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AgentSummary_data(table_name))


def fetch_RingCentral_AgentTime_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AgentTime_data(table_name))


def fetch_RingCentral_AgentTimeTTS_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AgentTimeTTS_data(table_name))


def fetch_RingCentral_AgentTimecard_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AgentTimecard_data(table_name))


def fetch_RingCentral_AllAttempts_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_AllAttempts_data(table_name))


def fetch_RingCentral_CDR_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_CDR_data(table_name))


def fetch_RingCentral_Agents_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_Agents_data(table_name))


def fetch_RingCentral_CallDetail_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_CallDetail_data(table_name))


def fetch_RingCentral_CallDetailHistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_CallDetailHistory_data(table_name))


def fetch_RingCentral_CallDetail_2_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_CallDetail_2_data(table_name))


def fetch_RingCentral_CallDetail_2_History_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_CallDetail_2_History_data(table_name))


def fetch_RingCentral_Campaigns_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_Campaigns_data(table_name))


def fetch_RingCentral_ContactEndReason_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_ContactEndReason_data(table_name))


def fetch_RingCentral_ContactTime_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_ContactTime_data(table_name))


def fetch_RingCentral_ContactTimeTTS_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_ContactTimeTTS_data(table_name))


def fetch_RingCentral_ExpandedCallDetail_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_ExpandedCallDetail_data(table_name))


def fetch_RingCentral_ListInventorybyModified_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_ListInventorybyModified_data(table_name))


def fetch_RingCentral_Media_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_Media_data(table_name))


def fetch_RingCentral_SkillDetail_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_SkillDetail_data(table_name))


def fetch_RingCentral_Skills_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_Skills_data(table_name))


def fetch_RingCentral_State_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_State_data(table_name))


def fetch_RingCentral_Teams_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_RingCentral_Teams_data(table_name))


def fetch_AlternateE911_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_AlternateE911_data(table_name))


def fetch_BillingDataReport_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_BillingDataReport_data(table_name))


def fetch_DisconnectedNumberDetails_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_DisconnectedNumberDetails_data(table_name))


def fetch_Inventory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_Inventory_data(table_name))


def fetch_NewNumberDetails_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_NewNumberDetails_data(table_name))


def fetch_PhoneNumberDetails_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_PhoneNumberDetails_data(table_name))


def fetch_PortInOrders_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_PortInOrders_data(table_name))


def fetch_PortOutOrders_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_PortOutOrders_data(table_name))


def fetch_UPS_QuantumView_Delivery_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_QuantumView_Delivery_data(table_name))


def fetch_UPS_QuantumView_Exception_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_QuantumView_Exception_data(table_name))


def fetch_UPS_QuantumView_Generic_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_QuantumView_Generic_data(table_name))


def fetch_UPS_QuantumView_Manifest_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_QuantumView_Manifest_data(table_name))


def fetch_UPS_QuantumView_Origin_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_QuantumView_Origin_data(table_name))


def fetch_UPS_InvoiceDetail_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_InvoiceDetail_data(table_name))


def fetch_UPS_InvoiceAggregated_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_InvoiceAggregated_data(table_name))


def fetch_UPS_Tracking_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_UPS_Tracking_data(table_name))


def fetch_provoke_sf_assethistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_assethistory_data(table_name))


def fetch_provoke_sf_auditlog_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_auditlog_data(table_name))


def fetch_provoke_sf_casehistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_casehistory_data(table_name))


def fetch_provoke_sf_contacthistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_contacthistory_data(table_name))


def fetch_provoke_sf_customerdocument_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_customerdocument_data(table_name))


def fetch_provoke_sf_lead_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_lead_data(table_name))


def fetch_provoke_sf_orderhistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_orderhistory_data(table_name))


def fetch_provoke_sf_recordtype_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_recordtype_data(table_name))


def fetch_provoke_sf_task_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_task_data(table_name))


def fetch_provoke_sf_workorderhistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_workorderhistory_data(table_name))


def fetch_provoke_sf_account_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_account_data(table_name))


def fetch_provoke_sf_accounthistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_accounthistory_data(table_name))


def fetch_provoke_sf_addresses_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_addresses_data(table_name))


def fetch_provoke_sf_campaignhistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_campaignhistory_data(table_name))


def fetch_provoke_sf_campaignmember_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_campaignmember_data(table_name))


def fetch_provoke_sf_case_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_case_data(table_name))


def fetch_provoke_sf_ccwsasset_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_ccwsasset_data(table_name))


def fetch_provoke_sf_ccwsassethistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_ccwsassethistory_data(table_name))


def fetch_provoke_sf_chatteractivity_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_chatteractivity_data(table_name))


def fetch_provoke_sf_chatterextension_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_chatterextension_data(table_name))


def fetch_provoke_sf_chatterextensionconfig_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_chatterextensionconfig_data(table_name))


def fetch_provoke_sf_dialer_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_dialer_data(table_name))


def fetch_provoke_sf_evaluation_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_evaluation_data(table_name))


def fetch_billing_calldetails_data_dispositions(conn, cursor, start_date, end_date, disposition_name):
    return fetch_data_count(conn, cursor,
                            lambda: get_billing_calldetails_data_dispositions(start_date, end_date, disposition_name))


def fetch_billing_cleanse_disposition_data(conn, cursor, start_date, end_date, disposition_name):
    return fetch_data_count(conn, cursor,
                            lambda: get_billing_cleanse_disposition_data(start_date, end_date, disposition_name))


def fetch_billing_calldetails_data_seconds_minutes(conn, cursor, start_date, end_date, disposition_name):
    return fetch_data_count(conn, cursor, lambda: get_billing_calldetails_data_seconds_minutes(start_date, end_date,
                                                                                               disposition_name))


def fetch_billing_cleanse_disposition_seconds_minutes(conn, cursor, start_date, end_date, disposition_name):
    return fetch_data_count(conn, cursor, lambda: get_billing_cleanse_disposition_seconds_minutes(start_date, end_date,
                                                                                                  disposition_name))


def fetch_provoke_sf_event_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_event_data(table_name))


def fetch_provoke_sf_leadhistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_leadhistory_data(table_name))


def fetch_provoke_sf_note_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_note_data(table_name))


def fetch_provoke_sf_opportunity_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_opportunity_data(table_name))


def fetch_provoke_sf_opportunitycontactrole_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_opportunitycontactrole_data(table_name))


def fetch_provoke_sf_orderitemhistory_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_orderitemhistory_data(table_name))


def fetch_provoke_sf_surveyresponse_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_surveyresponse_data(table_name))


def fetch_provoke_sf_user_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_user_data(table_name))


def fetch_provoke_sf_workorderlineitem_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_workorderlineitem_data(table_name))


def fetch_provoke_sf_workorder_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_workorder_data(table_name))


def fetch_provoke_sf_contact_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_contact_data(table_name))


def fetch_provoke_sf_asset_data(conn, cursor, table_name):
    """Fetch data from SF_Asset table."""
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_asset_data(table_name))


def fetch_provoke_sf_campaign_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_campaign_data(table_name))


def fetch_provoke_sf_order_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_order_data(table_name))


def fetch_provoke_sf_orderitem_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_orderitem_data(table_name))


def fetch_provoke_sf_product2_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_provoke_sf_product2_data(table_name))


# Column map (1-based)
C_COL = 3  # Customer ContactId
K_COL = 11  # AssetId
G_COL = 7  # Customer: Deactivated
H_COL = 8  # Employee: Deactivated
M_COL = 13  # Deleted (both)

# Define the fills & fonts
red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
red_font = Font(color="9C0006")  # dark red

green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
green_font = Font(color="006100")  # dark green


def get_last_row(sheet, col, start_row=3):
    """
    Find the last row in a given column that has a value.
    """
    max_row = sheet.max_row
    for row in range(max_row, start_row - 1, -1):
        if sheet.cell(row=row, column=col).value not in (None, ""):
            return row
    return start_row


def apply_conditional_formatting(sheet, cols, start_row=3):
    """
    Apply conditional formatting to given columns dynamically.
    Only apply to cells that actually contain TRUE or FALSE.
    """
    for col_letter in cols:
        col_index = openpyxl.utils.column_index_from_string(col_letter)
        end_row = get_last_row(sheet, col_index, start_row)

        cell_range = f"{col_letter}{start_row}:{col_letter}{end_row}"

        # FALSE rule (only if cell equals FALSE)
        sheet.conditional_formatting.add(
            cell_range,
            FormulaRule(formula=[f'ISNUMBER(SEARCH("FALSE",{col_letter}{start_row}))'],
                        fill=red_fill, font=red_font)
        )

        # TRUE rule (only if cell equals TRUE)
        sheet.conditional_formatting.add(
            cell_range,
            FormulaRule(formula=[f'ISNUMBER(SEARCH("TRUE",{col_letter}{start_row}))'],
                        fill=green_fill, font=green_font)
        )


def build_email_table_from_excel(file_path):
    wb = load_workbook(file_path)

    # === Contacts to be deactivated ===
    contact_html = """
    <h3>Contacts to be deactivated:</h3>
    <table border="1" cellpadding="5" cellspacing="0" style="border-collapse:collapse;">
      <tr style="background-color:#f2f2f2;">
        <th>Type</th><th>ContactID</th><th>UserID</th><th>Deactivated__c</th>
      </tr>
    """
    contact_rows_added = False
    seen_contacts = set()

    for sheet_name in ["Customer", "Employee"]:
        sheet = wb[sheet_name]
        type_name = sheet_name

        row_idx = 3
        while True:
            contact_id = sheet.cell(row=row_idx, column=3 if sheet_name == "Customer" else 4).value
            user_id = sheet.cell(row=row_idx, column=4 if sheet_name == "Customer" else 5).value
            deactivated_val = sheet.cell(row=row_idx,
                                         column=7 if sheet_name == "Customer" else 8).value

            if not contact_id and not user_id:
                break

            if str(deactivated_val).strip().lower() == "false":
                if contact_id not in seen_contacts:  # avoid duplicates
                    seen_contacts.add(contact_id)
                    contact_rows_added = True
                    contact_html += f"""
                    <tr>
                      <td>{type_name}</td>
                      <td>{contact_id}</td>
                      <td>{user_id}</td>
                      <td>{str(deactivated_val).upper()}</td>
                    </tr>
                    """
            row_idx += 1

    if not contact_rows_added:
        contact_html += """
        <tr>
          <td colspan="4" style="text-align:center;">None</td>
        </tr>
        """

    contact_html += "</table>"

    # === Assets to be deleted ===
    asset_html = """
    <h3>Assets to be deleted:</h3>
    <table border="1" cellpadding="5" cellspacing="0" style="border-collapse:collapse;">
      <tr style="background-color:#f2f2f2;">
        <th>Type</th><th>AssetID</th><th>SerialNumber</th><th>Deleted__c</th>
      </tr>
    """
    asset_rows_added = False
    seen_assets = set()

    for sheet_name in ["Customer", "Employee"]:
        sheet = wb[sheet_name]
        type_name = sheet_name

        row_idx = 3
        while True:
            asset_id = sheet.cell(row=row_idx, column=11).value
            serial = sheet.cell(row=row_idx, column=12).value
            deleted_val = sheet.cell(row=row_idx, column=13).value

            if not asset_id and not serial:
                break

            if str(deleted_val).strip().lower() == "false":
                if asset_id not in seen_assets:  # avoid duplicates
                    seen_assets.add(asset_id)
                    asset_rows_added = True
                    asset_html += f"""
                    <tr>
                      <td>{type_name}</td>
                      <td>{asset_id}</td>
                      <td>{serial}</td>
                      <td>{str(deleted_val).upper()}</td>
                    </tr>
                    """
            row_idx += 1

    if not asset_rows_added:
        asset_html += """
        <tr>
          <td colspan="4" style="text-align:center;">None</td>
        </tr>
        """

    asset_html += "</table>"

    return contact_html + "<br>" + asset_html


def duplicate_excel(file_path: str) -> str:
    new_file = file_path.replace(".xlsx", "_updated.xlsx")
    shutil.copy(file_path, new_file)
    return new_file


def _normalize_bool(value):
    if value is None:
        return None
    s = str(value).strip().lower()
    if s in {"true", "t", "1", "yes", "y"}:
        return True
    if s in {"false", "f", "0", "no", "n"}:
        return False
    if value is True or value is False:
        return value
    if value == 1:
        return True
    if value == 0:
        return False
    return None


def read_ids(sheet, start_row: int = 3,
             contact_col: int = C_COL,
             asset_col: int = K_COL):
    contact_ids, asset_ids = [], []
    for row in sheet.iter_rows(min_row=start_row, values_only=False):
        cval = row[contact_col - 1].value
        kval = row[asset_col - 1].value
        if cval is not None and str(cval).strip():
            contact_ids.append(str(cval).strip())
        if kval is not None and str(kval).strip():
            asset_ids.append(str(kval).strip())
    return contact_ids, asset_ids


def run_status_query(cursor, query_template: str, ids: Iterable[str]) -> Dict[str, bool]:
    ids = list(dict.fromkeys(ids))
    if not ids:
        return {}
    in_list = ",".join("'" + i.replace("'", "''") + "'" for i in ids)
    sql = query_template.format(ids=in_list)
    cursor.execute(sql)
    mapping = {}
    for row in cursor.fetchall():
        _id = str(row[0])
        status_raw = row[1] if len(row) > 1 else None
        mapping[_id] = _normalize_bool(status_raw)
    return mapping


def update_sheet_by_map(sheet,
                        start_row: int,
                        contact_col: int,
                        deactivated_col: int,
                        deleted_col: int,
                        contact_status_map: Dict[str, bool],
                        asset_status_map: Dict[str, bool],
                        write_missing_blank: bool = True):
    row_idx = start_row
    while True:
        contact_id = sheet.cell(row=row_idx, column=contact_col).value
        asset_id = sheet.cell(row=row_idx, column=K_COL).value

        if (contact_id is None or str(contact_id).strip() == "") and \
                (asset_id is None or str(asset_id).strip() == ""):
            break

        if contact_id is not None and str(contact_id).strip():
            cid = str(contact_id).strip()
            val = contact_status_map.get(cid, None)
            if val is None and write_missing_blank:
                sheet.cell(row=row_idx, column=deactivated_col).value = None
            elif val is not None:
                sheet.cell(row=row_idx, column=deactivated_col).value = val

        if asset_id is not None and str(asset_id).strip():
            aid = str(asset_id).strip()
            val = asset_status_map.get(aid, None)
            if val is None and write_missing_blank:
                sheet.cell(row=row_idx, column=deleted_col).value = None
            elif val is not None:
                sheet.cell(row=row_idx, column=deleted_col).value = val

        row_idx += 1


def process_customer_tab(workbook, cursor):
    sheet = workbook["Customer"]
    contact_ids, asset_ids = read_ids(sheet, start_row=3,
                                      contact_col=C_COL,
                                      asset_col=K_COL)
    contact_map = run_status_query(cursor, CUSTOMER_CONTACT_QUERY, contact_ids)
    asset_map = run_status_query(cursor, CUSTOMER_ASSET_QUERY, asset_ids)

    update_sheet_by_map(
        sheet, start_row=3,
        contact_col=C_COL,  # Customer ContactId = C
        deactivated_col=G_COL,  # G
        deleted_col=M_COL,  # M
        contact_status_map=contact_map,
        asset_status_map=asset_map,
        write_missing_blank=True
    )

    # Apply formatting to G (Deactivated) and M (Deleted)
    apply_conditional_formatting(sheet, cols=["G", "M"], start_row=3)


def process_employee_tab(workbook, cursor):
    sheet = workbook["Employee"]
    contact_ids, asset_ids = read_ids(sheet, start_row=3,
                                      contact_col=4,  # Employee ContactId = D
                                      asset_col=K_COL)
    contact_map = run_status_query(cursor, EMPLOYEE_CONTACT_QUERY, contact_ids)
    asset_map = run_status_query(cursor, EMPLOYEE_ASSET_QUERY, asset_ids)

    update_sheet_by_map(
        sheet, start_row=3,
        contact_col=4,  # Employee ContactId = D
        deactivated_col=H_COL,  # H
        deleted_col=M_COL,  # M
        contact_status_map=contact_map,
        asset_status_map=asset_map,
        write_missing_blank=True
    )

    # Apply formatting to H (Deactivated) and M (Deleted)
    apply_conditional_formatting(sheet, cols=["H", "M"], start_row=3)


def read_comma_separated_txt(file_path, encoding='utf-8'):
    """
    Reads a comma-separated TXT file into a pandas DataFrame.

    Parameters:
        file_path (str): Path to the TXT file.
        encoding (str): File encoding, default is 'utf-8'.

    Returns:
        pd.DataFrame: DataFrame containing the file data.
    """
    try:
        file_path = resource_path / file_path
        df = pd.read_csv(file_path, sep=',', encoding=encoding, dtype=str,       # force all columns to string
            low_memory=False)
        return df
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
    except pd.errors.EmptyDataError:
        print(f"Error: No data found in file: {file_path}")
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")


def fetch_soa_gold_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_soa_gold_data(table_name))


def fetch_cdr_gold_data(conn, cursor, disposition):
    return fetch_data_count(conn, cursor, lambda: get_cdr_gold_data(disposition))


def fetch_cdri_gold_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_cdri_gold_data())


def fetch_cntr_gold_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_cntr_gold_data())


def fetch_log_gold_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_log_gold_data(table_name))


def fetch_esn_iesn_gold_data(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_esn_iesn_gold_data(table_name))


def fetch_ipas_gold_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_ipas_gold_data())


def fetch_cdr_data_from_files(file_path):
    df = read_comma_separated_txt(file_path)
    df = df[df["HandoffTime"].str[:10] == "05/01/2025"]
    return df


def fetch_provoke_bronze_sf_casehistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_case_history_source_query(comparison_date))


def fetch_provoke_bronze_sf_casehistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_case_history_target_query(comparison_date))


def fetch_provoke_bronze_sf_accounthistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_account_history_source_query(comparison_date))


def fetch_provoke_bronze_sf_accounthistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_account_history_target_query(comparison_date))


def fetch_provoke_bronze_sf_assethistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_asset_history_source_query(comparison_date))


def fetch_provoke_bronze_sf_assethistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_asset_history_target_query(comparison_date))


def fetch_provoke_bronze_sf_contacthistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_contact_history_source_query(comparison_date))


def fetch_provoke_bronze_sf_contacthistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_contact_history_target_query(comparison_date))


def fetch_provoke_bronze_sf_dialer_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_dialer_source_query(comparison_date))


def fetch_provoke_bronze_sf_dialer_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_dialer_target_query(comparison_date))


def fetch_provoke_bronze_sf_leadhistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_leadhistory_source_query(comparison_date))


def fetch_provoke_bronze_sf_leadhistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_leadhistory_target_query(comparison_date))


def fetch_provoke_bronze_sf_note_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_note_source_query(comparison_date))


def fetch_provoke_bronze_sf_note_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_note_target_query(comparison_date))


def fetch_provoke_bronze_sf_opportunitycontactrole_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_opportunitycontactrole_source_query(comparison_date))


def fetch_provoke_bronze_sf_opportunitycontactrole_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_opportunitycontactrole_target_query(comparison_date))


def fetch_provoke_bronze_sf_orderhistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_orderhistory_source_query(comparison_date))


def fetch_provoke_bronze_sf_orderhistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_orderhistory_target_query(comparison_date))


def fetch_provoke_bronze_sf_recordtype_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_recordtype_source_query(comparison_date))


def fetch_provoke_bronze_sf_recordtype_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_recordtype_target_query(comparison_date))


def fetch_provoke_bronze_sf_orderitemhistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_orderitemhistory_source_query(comparison_date))


def fetch_provoke_bronze_sf_orderitemhistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_orderitemhistory_target_query(comparison_date))


def fetch_provoke_bronze_sf_survey_response_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_survey_response__c_source_query(comparison_date))


def fetch_provoke_bronze_sf_survey_response_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_survey_response__c_target_query(comparison_date))


def fetch_provoke_bronze_sf_transunion_response_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_transunion_response__c_source_query(comparison_date))


def fetch_provoke_bronze_sf_transunion_response_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_transunion_response__c_target_query(comparison_date))


def fetch_provoke_bronze_sf_workorderhistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_workorderhistory_source_query(comparison_date))


def fetch_provoke_bronze_sf_workorderhistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_workorderhistory_target_query(comparison_date))


def fetch_provoke_bronze_sf_workorderlineitem_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_workorderlineitem_source_query(comparison_date))


def fetch_provoke_bronze_sf_workorderlineitem_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_workorderlineitem_target_query(comparison_date))


def fetch_provoke_bronze_sf_addresses_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_addresses__c_source_query(comparison_date))


def fetch_provoke_bronze_sf_addresses_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_addresses__c_target_query(comparison_date))


def fetch_provoke_bronze_sf_audit_log_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_audit_log__c_source_query(comparison_date))


def fetch_provoke_bronze_sf_audit_log_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_audit_log__c_target_query(comparison_date))


def fetch_provoke_bronze_sf_ccws_asset_history_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_ccws_asset_history__c_source_query(comparison_date))


def fetch_provoke_bronze_sf_ccws_asset_history_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_ccws_asset_history__c_target_query(comparison_date))


def fetch_provoke_bronze_sf_ccws_asset_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_ccws_asset__c_source_query(comparison_date))


def fetch_provoke_bronze_sf_ccws_asset_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_ccws_asset__c_target_query(comparison_date))


def fetch_provoke_bronze_sf_campaignhistory_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_campaignhistory_source_query(comparison_date))


def fetch_provoke_bronze_sf_campaignhistory_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_campaignhistory_target_query(comparison_date))


def fetch_provoke_bronze_sf_campaignmember_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_campaignmember_source_query(comparison_date))


def fetch_provoke_bronze_sf_campaignmember_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_campaignmember_target_query(comparison_date))


def fetch_provoke_bronze_sf_event_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_event_source_query(comparison_date))


def fetch_provoke_bronze_sf_event_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_event_target_query(comparison_date))


def fetch_provoke_bronze_sf_user_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_user_source_query(comparison_date))


def fetch_provoke_bronze_sf_user_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_user_target_query(comparison_date))


def fetch_provoke_bronze_sf_account_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_account_source_query(comparison_date))


def fetch_provoke_bronze_sf_account_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_account_target_query(comparison_date))


def fetch_provoke_bronze_sf_customer_document_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_customer_document_source_query(comparison_date))


def fetch_provoke_bronze_sf_customer_document_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_customer_document_target_query(comparison_date))


def fetch_provoke_bronze_sf_evaluation_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_evaluation_source_query(comparison_date))


def fetch_provoke_bronze_sf_evaluation_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_evaluation_target_query(comparison_date))


def fetch_provoke_bronze_sf_opportunity_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_opportunity_source_query(comparison_date))


def fetch_provoke_bronze_sf_opportunity_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_opportunity_target_query(comparison_date))


def fetch_provoke_bronze_sf_task_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_task_source_query(comparison_date))


def fetch_provoke_bronze_sf_task_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_task_target_query(comparison_date))


def fetch_provoke_bronze_sf_case_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_case_source_query(comparison_date))


def fetch_provoke_bronze_sf_case_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_case_target_query(comparison_date))


def fetch_provoke_bronze_sf_orderitem_data_source(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_order_item_source_query(comparison_date))


def fetch_provoke_bronze_sf_orderitem_data_target(conn, cursor, table_name, comparison_date):
    return fetch_data_count(conn, cursor, lambda: get_sf_order_item_target_query(comparison_date))


def fetch_provoke_bronze_sf_chatteractivity_data_source(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_chatter_activity_source_query())


def fetch_provoke_bronze_sf_chatteractivity_data_target(conn, cursor, table_name):
    return fetch_data_count(conn, cursor, lambda: get_sf_chatter_activity_target_query())


def fetch_cdri_data_from_files(file_path):
    df = read_comma_separated_txt(file_path)
    df = df[df["HandoffTime"].str[:10] == "05/01/2025"]
    return df


def fetch_nums_gold_data(conn, cursor):
    return fetch_data_count(conn, cursor , lambda: get_nums_gold_data())


def fetch_asr_cdr_source_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_asr_cdr_data_source())


def fetch_asr_cdr_target_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_asr_cdr_data_target())


def fetch_cdr_couchbase_datewise_source_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_cdr_couchbase_datewise_source_data())


def fetch_cdr_couchbase_datewise_target_data(conn, cursor):
    return fetch_data_count(conn, cursor, lambda: get_cdr_couchbase_datewise_target_data())


