from behave import when, then, given
from utils.utils import *
from sql_connections.fabric_sql_connection import get_sql_connection, load_config
from sql_connections.prod_sql2_connection import get_sql_connection as get_sql_connection_source
from html_report_generator import *


@when('I compare rolka_dim_asset data between "{silver_table}" and "{gold_table}"')
def step_compare_dim_asset(context, silver_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Silver and Gold not established.")

    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if silver_table != "Silver.clm.SF_Asset" or gold_table != "Gold.rolka.DimAsset":
        raise ValueError(
            f"Expected silver table 'Silver.clm.SF_Asset' and gold table 'Gold.rolka.DimAsset', but got '{silver_table}' and '{gold_table}'")

    comparison_result = compare_dim_asset(conn_silver, cursor_silver, conn_gold, cursor_gold)
    context.comparison_result = comparison_result
    context.silver_table = silver_table
    context.gold_table = gold_table


@then('a comparison report is generated for the rolka_dim_asset data')
def step_generate_validation_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        return

    html_report = generate_dim_asset_report(context.comparison_result)
    save_html_report(html_report)
    print("✅ rolka_dim_asset Comparison Report generated successfully.")


@when('I compare rolka_dim_contact data between "{silver_table}" and "{gold_table}"')
def step_compare_dim_contact(context, silver_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Silver and Gold not established.")

    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if silver_table != "Silver.clm.SF_Contact" or gold_table != "Gold.rolka.DimContact":
        raise ValueError(
            f"Expected silver table 'Silver.clm.SF_Contact' and gold table 'Gold.rolka.DimContact', but got '{silver_table}' and '{gold_table}'")

    comparison_result = compare_dim_contact(conn_silver, cursor_silver, conn_gold, cursor_gold)
    context.comparison_result = comparison_result
    context.silver_table = silver_table
    context.gold_table = gold_table


@then('a comparison report is generated for the rolka_dim_contact data')
def step_generate_validation_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        return

    html_report = generate_dim_contact_report(context.comparison_result)
    save_html_report(html_report)
    print("✅ rolka_dim_contact Comparison Report generated successfully.")


@when('I compare rolka_dim_document_status data between "{source_table}" and "{target_table}"')
def step_compare_dim_document_status(context, source_table, target_table):
    """Compare DimDocumentStatus data between Silver and Gold environments"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Silver and Gold not established.")

    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if source_table != "Silver.[clm].[SF_CustomerDocument]" or target_table != "Gold.[rolka].[DimDocumentStatus]":
        raise ValueError(
            f"Expected source table 'Silver.[clm].[SF_CustomerDocument]' and target table 'Gold.[rolka].[DimDocumentStatus]', but got '{source_table}' and '{target_table}'")

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    # Fetch and compare data
    context.comparison_result = compare_dim_document_status(
        conn_silver, cursor_silver,
        conn_gold, cursor_gold
    )

    # Store table names for report generation
    context.source_table = source_table
    context.target_table = target_table

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        assert False, "No data to compare"


@then('a comparison report is generated for the rolka_dim_document_status data')
def step_generate_dim_document_status_report(context):
    """Generate an HTML report for the DimDocumentStatus comparison"""
    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"dim_document_status_validation_{timestamp}.html"

    # Generate and save report
    html_report = generate_dim_document_status_report(context.comparison_result)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare rolka_dim_product data between "{silver_table}" and "{gold_table}"')
def step_compare_dim_product(context, silver_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Silver and Gold not established.")

    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if silver_table != "Silver.clm.SF_Product2" or gold_table != "Gold.rolka.DimProduct":
        raise ValueError(
            f"Expected silver table 'Silver.clm.SF_Product2' and gold table 'Gold.rolka.DimProduct', but got '{silver_table}' and '{gold_table}'")

    comparison_result = compare_dim_product(conn_silver, cursor_silver, conn_gold, cursor_gold)
    context.comparison_result = comparison_result
    context.silver_table = silver_table
    context.gold_table = gold_table


@then('a comparison report is generated for the rolka_dim_product data')
def step_generate_validation_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        return

    html_report = generate_dim_product_report(context.comparison_result)
    save_html_report(html_report)
    print("✅ rolka_dim_product Comparison Report generated successfully.")


@when('I compare rolka_dim_response data between "{bronze_table}", "{silver_table}", and "{gold_table}"')
def step_compare_dim_response(context, bronze_table, silver_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    bronze_key = f"Bronze_{environment}"
    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if bronze_key not in context.connections or silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Bronze, Silver, and Gold not established.")

    conn_bronze, cursor_bronze = context.connections[bronze_key]
    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if bronze_table != "Bronze.trsurd.RolkaResponse" or silver_table != "Silver.clm.TRSURD_RolkaResponse" or gold_table != "Gold.rolka.DimRolkaResponse":
        raise ValueError(
            f"Expected bronze table 'Bronze.trsurd.RolkaResponse', silver table 'Silver.clm.TRSURD_RolkaResponse', and gold table 'Gold.rolka.DimRolkaResponse', but got '{bronze_table}', '{silver_table}', and '{gold_table}'")

    comparison_result = compare_rolka_response(conn_bronze, cursor_bronze, conn_silver, cursor_silver, conn_gold,
                                               cursor_gold)
    context.comparison_result = comparison_result
    context.bronze_table = bronze_table
    context.silver_table = silver_table
    context.gold_table = gold_table


@then('a comparison report is generated for the rolka_dim_response data')
def step_generate_validation_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        return

    html_report = generate_html_report_for_rolka_response(context.comparison_result)
    save_html_report(html_report)
    print("✅ rolka_dim_response Comparison Report generated successfully.")


@when('I compare rolka_dim_rolka_review_status data between "{bronze_table}", "{silver_table}", and "{gold_table}"')
def step_compare_dim_rolka_review_status(context, bronze_table, silver_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    bronze_key = f"Bronze_{environment}"
    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if bronze_key not in context.connections or silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Bronze, Silver, and Gold not established.")

    conn_bronze, cursor_bronze = context.connections[bronze_key]
    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if bronze_table != "Bronze.[trsurd].[RolkaReviewStatus]" or silver_table != "Silver.[clm].[TRSURD_RolkaReviewStatus]" or gold_table != "Gold.[rolka].[DimRolkaReviewStatus]":
        raise ValueError(
            f"Expected bronze table 'Bronze.[trsurd].[RolkaReviewStatus]', silver table 'Silver.[clm].[TRSURD_RolkaReviewStatus]', and gold table 'Gold.[rolka].[DimRolkaReviewStatus]', but got '{bronze_table}', '{silver_table}', and '{gold_table}'")

    comparison_result = compare_review_status(conn_bronze, cursor_bronze, conn_silver, cursor_silver, conn_gold,
                                              cursor_gold)
    context.comparison_result = comparison_result
    context.bronze_table = bronze_table
    context.silver_table = silver_table
    context.gold_table = gold_table


@then('a comparison report is generated for the rolka_dim_rolka_review_status data')
def step_generate_validation_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        return

    html_report = generate_html_report_for_review_status(
        context.comparison_result,
        context.bronze_table,
        context.silver_table,
        context.gold_table
    )
    save_html_report(html_report)
    print("✅ rolka_dim_rolka_review_status Comparison Report generated successfully.")


@when('I compare rolka_dim_transunion_response data between "{source_table}" and "{target_table}"')
def step_compare_dim_transunion_response(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    silver_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"
    if silver_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Silver and Gold not established.")

    conn_silver, cursor_silver = context.connections[silver_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if source_table != "Silver.clm.SF_TransUnionResponse" or target_table != "Gold.rolka.DimTransUnionResponse":
        raise ValueError(
            f"Expected source table 'Silver.clm.SF_TransUnionResponse' and target table 'Gold.rolka.DimTransUnionResponse', but got '{source_table}' and '{target_table}'")

    comparison_result = compare_dim_trans_union_response(conn_silver, cursor_silver, conn_gold, cursor_gold)
    context.comparison_result = comparison_result
    context.source_table = source_table
    context.target_table = target_table


@then('a comparison report is generated for the rolka_dim_transunion_response data')
def step_generate_validation_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        return

    html_report = generate_dim_trans_union_response_report(context.comparison_result)
    save_html_report(html_report)
    print("✅ rolka_dim_transunion_response Comparison Report generated successfully.")


@when('I compare rolka_DimAgent_table data between "{source_table}" and "{target_table}"')
def step_compare_dim_agent_data(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Silver_{environment}"
    target_key = f"Gold_{environment}"

    if source_key not in context.connections or target_key not in context.connections:
        raise ValueError("Connections for Silver or Gold not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]

    context.table_name = "rolka_DimAgent_table"
    context.silver_table = "Silver.clm.SF_CustomerDocument"
    context.gold_table = "Gold.rolka.DimAgent"

    # Perform the comparison using the existing function
    comparison_result = compare_dim_agent(conn_source, cursor_source, conn_target, cursor_target)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the rolka_DimAgent_table data')
def step_generate_dim_agent_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Status'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_dim_agent_report(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_DimAgent_table. Check the report for details."
    )

    print(f"✅ Comparison Report for rolka_DimAgent_table data generated with {mismatch_count} mismatches.")


@when('I compare rolka_DimDocumentType_table data between "{source_table}" and "{target_table}"')
def step_compare_dim_document_type_data(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Silver_{environment}"
    target_key = f"Gold_{environment}"

    if source_key not in context.connections or target_key not in context.connections:
        raise ValueError("Connections for Silver or Gold not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]

    context.table_name = "rolka_DimDocumentType_table"
    context.silver_table = "Silver.clm.SF_CustomerDocument"
    context.gold_table = "Gold.rolka.DimDocumentType"

    # Perform the comparison using the existing function
    comparison_result = compare_dim_document_type(conn_source, cursor_source, conn_target, cursor_target)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the rolka_DimDocumentType_table data')
def step_generate_dim_document_type_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Status'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_dim_document_type_report(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_DimDocumentType_table. Check the report for details."
    )

    print(f"✅ Comparison Report for rolka_DimDocumentType_table data generated with {mismatch_count} mismatches.")


@when('I compare rolka_DimEvent_table data between "{source_table}", "{target_table}", and "{gold_table}"')
def step_compare_rolka_event_data(context, source_table, target_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Bronze_{environment}"
    target_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if source_key not in context.connections or target_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Bronze, Silver, or Gold not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    context.table_name = "rolka_DimEvent_table"
    context.bronze_table = "Bronze.trsurd.RolkaEvent"
    context.silver_table = "Silver.clm.TRSURD_RolkaEvent"
    context.gold_table = "Gold.rolka.DimEvent"

    # Perform the comparison using the existing function
    comparison_result = compare_rolka_event(conn_source, cursor_source, conn_target, cursor_target, conn_gold,
                                            cursor_gold)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the rolka_DimEvent_table data')
def step_generate_rolka_event_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_html_report_for_rolka_event(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_DimEvent_table. Check the report for details."
    )

    print(f"✅ Comparison Report for rolka_DimEvent_table data generated with {mismatch_count} mismatches.")


@when('I compare rolka_DimIDVstatus_table data between "{source_table}", "{target_table}", and "{gold_table}"')
def step_compare_idv_status_data(context, source_table, target_table, gold_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Bronze_{environment}"
    target_key = f"Silver_{environment}"
    gold_key = f"Gold_{environment}"

    if source_key not in context.connections or target_key not in context.connections or gold_key not in context.connections:
        raise ValueError("Connections for Bronze, Silver, or Gold not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]
    conn_gold, cursor_gold = context.connections[gold_key]

    context.table_name = "rolka_DimIDVstatus_table"
    context.bronze_table = "Bronze.trsurd.RolkaIDVStatus"
    context.silver_table = "Silver.clm.TRSURD_RolkaIDVStatus"
    context.gold_table = "Gold.rolka.DimRolkaIDVStatus"

    # Perform the comparison using the existing function
    comparison_result = compare_idv_status(conn_source, cursor_source, conn_target, cursor_target, conn_gold,
                                           cursor_gold)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the rolka_DimIDVstatus_table data')
def step_generate_idv_status_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_html_report_for_idv_status(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_DimIDVstatus_table. Check the report for details."
    )

    print(f"✅ Comparison Report for rolka_DimIDVstatus_table data generated with {mismatch_count} mismatches.")


@when('I compare rolka_FactDocument_table data for {days_back:d} days back')
def step_compare_fact_document_data(context, days_back):
    """Compare FactDocument data for a specific number of days back"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    # Calculate the comparison date (X days back)
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")
    comparison_date_key = int(comparison_date.replace("-", ""))

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "rolka_FactDocument_table"

    # Perform the comparison using the existing function without limiting the number of ContactKeys
    comparison_results, total_matches, total_mismatches, mismatched_contact_keys = compare_fact_document(conn_gold,
                                                                                                         cursor_gold,
                                                                                                         comparison_date_key,
                                                                                                         limit=None)
    context.comparison_results = comparison_results
    context.total_matches = total_matches
    context.total_mismatches = total_mismatches
    context.mismatched_contact_keys = mismatched_contact_keys

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if not comparison_results:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        context.no_data = True
    else:
        context.no_data = False


@then('a comparison report is generated for the rolka_FactDocument_table data')
def step_generate_fact_document_report(context):
    if not hasattr(context, 'comparison_results'):
        raise ValueError("Comparison results not set. Ensure the 'When' step sets context.comparison_results.")

    # Check if no data was found or comparison_results is empty
    if hasattr(context, 'no_data') and context.no_data:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Check if comparison_results is empty
    if not context.comparison_results:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_document_validation_{timestamp}.html"

    # Generate the HTML report using the existing function
    html_report = generate_factdocument_html_report(
        context.comparison_results,
        context.total_matches,
        context.total_mismatches,
        context.mismatched_contact_keys
    )
    save_html_report(html_report)

    # Print mismatches but don't fail the test
    if context.total_mismatches > 0:
        print(
            f"Found {context.total_mismatches} mismatched records in rolka_FactDocument_table. Check the report for details.")

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare rolka_FactRegistration_table data for {days_back:d} days back')
def step_compare_fact_registration_data(context, days_back):
    """Compare FactRegistration data for a specific number of days back"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    # Calculate the comparison date (X days back)
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")
    comparison_date_key = int(comparison_date.replace("-", ""))

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "rolka_FactRegistration_table"

    # Perform the comparison using the existing function without limiting the number of ContactKeys
    comparison_results, total_matches, total_mismatches, mismatched_contact_keys = compare_fact_registration(conn_gold,
                                                                                                             cursor_gold,
                                                                                                             comparison_date_key,
                                                                                                             limit=None)
    context.comparison_results = comparison_results
    context.total_matches = total_matches
    context.total_mismatches = total_mismatches
    context.mismatched_contact_keys = mismatched_contact_keys

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if not comparison_results:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the rolka_FactRegistration_table data')
def step_generate_fact_registration_report(context):
    if not hasattr(context, 'comparison_results'):
        raise ValueError("Comparison results not set. Ensure the 'When' step sets context.comparison_results.")

    # Check if comparison_results is empty
    if not context.comparison_results:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_registration_validation_{timestamp}.html"

    # Generate the HTML report using the existing function
    html_report = generate_factregistration_html_report(
        context.comparison_results,
        context.total_matches,
        context.total_mismatches,
        context.mismatched_contact_keys
    )
    save_html_report(html_report)

    # Print mismatches but don't fail the test
    if context.total_mismatches > 0:
        print(
            f"Found {context.total_mismatches} mismatched records in rolka_FactRegistration_table. Check the report for details.")

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare rolka_FactUsage_table data for {days_back:d} days back')
def step_compare_fact_usage_data(context, days_back):
    """Compare FactUsage data for a specific number of days back"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    # Calculate the comparison date (X days back)
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")
    comparison_date_key = int(comparison_date.replace("-", ""))

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "rolka_FactUsage_table"

    # Perform the comparison using the existing function without limiting the number of ContactKeys
    comparison_results, total_matches, total_mismatches, mismatched_contact_keys = compare_fact_usage(conn_gold,
                                                                                                      cursor_gold,
                                                                                                      comparison_date_key,
                                                                                                      limit=None)
    context.comparison_results = comparison_results
    context.total_matches = total_matches
    context.total_mismatches = total_mismatches
    context.mismatched_contact_keys = mismatched_contact_keys

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if not comparison_results:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the rolka_FactUsage_table data')
def step_generate_fact_usage_report(context):
    if not hasattr(context, 'comparison_results'):
        raise ValueError("Comparison results not set. Ensure the 'When' step sets context.comparison_results.")

    # Check if comparison_results is empty
    if not context.comparison_results:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_usage_validation_{timestamp}.html"

    # Generate the HTML report using the existing function
    html_report = generate_factusage_html_report(
        context.comparison_results,
        context.total_matches,
        context.total_mismatches,
        context.mismatched_contact_keys
    )
    save_html_report(html_report)

    # Print mismatches but don't fail the test
    if context.total_mismatches > 0:
        print(
            f"Found {context.total_mismatches} mismatched records in rolka_FactUsage_table. Check the report for details.")

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare rolka_ProcessStatus_table data between "{source_table}" and "{target_table}"')
def step_compare_process_status_data(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Bronze_{environment}"
    target_key = f"Silver_{environment}"

    if source_key not in context.connections or target_key not in context.connections:
        raise ValueError("Connections for Bronze or Silver not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]

    context.table_name = "rolka_ProcessStatus_table"
    context.bronze_table = "Bronze.trsurd.ProcessStatus"
    context.silver_table = "Silver.clm.TRSURD_ProcessStatus"

    # Perform the comparison using the existing function
    comparison_result = compare_process_status(conn_source, cursor_source, conn_target, cursor_target)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the rolka_ProcessStatus_table data')
def step_generate_process_status_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_html_report_for_process_status(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_ProcessStatus_table. Check the report for details."
    )

    print(f"✅ Comparison Report for rolka_ProcessStatus_table data generated with {mismatch_count} mismatches.")


@when('I compare rolka_TRSURDcustomer_table data for {days_back:d} days back')
def step_compare_customer_data(context, days_back):
    """Compare TRSURD Customer data for a specific number of days back"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Bronze_{environment}"
    target_key = f"Silver_{environment}"

    if source_key not in context.connections or target_key not in context.connections:
        raise ValueError("Connections for Bronze or Silver not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]

    # Calculate the comparison date (X days back)
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "rolka_TRSURDcustomer_table"
    context.bronze_table = "Bronze.trsurd.Customer"
    context.silver_table = "Silver.clm.TRSURD_Customer"

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Perform the comparison using the existing function with the comparison date
    comparison_result = compare_bronze_to_silver(conn_source, cursor_source, conn_target, cursor_target,
                                                 comparison_date)
    context.comparison_result = comparison_result

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the rolka_TRSURDcustomer_table data')
def step_generate_customer_report(context):
    """Generate an HTML report for the TRSURD Customer comparison"""
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    # Record start time for performance tracking
    context.report_start_time = time.time()

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"trsurd_customer_validation_{timestamp}.html"

    # Generate the HTML report using the existing function
    html_report = generate_html_report_for_customer(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_TRSURDcustomer_table. Check the report for details."
    )

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")

    print(f"✅ Comparison Report for rolka_TRSURDcustomer_table data generated with {mismatch_count} mismatches.")


@when('I compare rolka_TRSURDDocument data for {days_back:d} days back')
def step_compare_rolka_TRSURDDocument_data(context, days_back):
    """Compare TRSURD Document data for a specific number of days back"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    source_key = f"Bronze_{environment}"
    target_key = f"Silver_{environment}"

    if source_key not in context.connections or target_key not in context.connections:
        raise ValueError("Connections for Bronze or Silver not established.")

    conn_source, cursor_source = context.connections[source_key]
    conn_target, cursor_target = context.connections[target_key]

    # Calculate the comparison date (X days back)
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "rolka_TRSURDDocument"
    context.bronze_table = "Bronze.trsurd.Document"
    context.silver_table = "Silver.clm.TRSURD_Document"

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Compare the document data using the renamed compare_rolka_TRSURDDocument function with the comparison date
    comparison_result = compare_rolka_TRSURDDocument(conn_source, cursor_source, conn_target, cursor_target,
                                                     comparison_date)
    context.comparison_result = comparison_result

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the rolka_TRSURDDocument data')
def step_generate_rolka_TRSURDDocument_report(context):
    """Generate an HTML report for the TRSURD Document comparison"""
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    # Record start time for performance tracking
    context.report_start_time = time.time()

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"trsurd_document_validation_{timestamp}.html"

    # Generate the HTML report using the renamed generate_html_report_for_rolka_TRSURDDocument function
    html_report = generate_html_report_for_rolka_TRSURDDocument(comparison_df)
    save_html_report(html_report)
    context.html_report = html_report

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in rolka_TRSURDDocument. Check the report for details."
    )

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")

    print(f"✅ Comparison Report for rolka_TRSURDDocument data generated with {mismatch_count} mismatches.")


def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}
