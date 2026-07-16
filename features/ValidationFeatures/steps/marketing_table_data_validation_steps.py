from behave import when, then, given
from utils.utils import *
from sql_connections.fabric_sql_connection import get_sql_connection, load_config
from sql_connections.prod_sql2_connection import get_sql_connection as get_sql_connection_source
from html_report_generator import *


@given('the database connections is established for {environment}')
def step_establish_connections(context, environment):
    valid_environments = ["fabric_test", "fabric_dev", "fabric_prod", "prod"]
    if environment not in valid_environments:
        raise ValueError(f"Invalid environment: {environment}. Must be one of {valid_environments}")

    if not hasattr(context, 'connections'):
        context.connections = {}

    context.current_environment = environment

    layers = ["Bronze", "Silver", "Gold"]
    config = load_config()
    for layer in layers:
        connection_key = f"{layer}_{environment}"
        if connection_key not in context.connections:
            conn, cursor = get_sql_connection(config, layer, environment)
            context.connections[connection_key] = (conn, cursor)


@given('the database connections are established for "{source_layer}" and "{target_layer}" in "{environment}"')
def step_establish_connections(context, source_layer, target_layer, environment):
    config = load_config()
    if source_layer == "prodsql2/prod":
        context.conn_source, context.cursor_source = get_sql_connection_source(config)
    else:
        context.conn_source, context.cursor_source = get_sql_connection(config, source_layer, environment)

    context.conn_target, context.cursor_target = get_sql_connection(config, target_layer, environment)


@when('I compare mkt_DimAsset_table data between "{source_table}" and "{target_table}"')
def step_compare_mkt_dim_asset_data(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    context.table_name = "mkt_DimAsset_table"
    context.source_table = source_table
    context.target_table = target_table

    # Perform the comparison using the existing function
    comparison_result = compare_mkt_dim_asset(conn_gold, cursor_gold)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the mkt_DimAsset_table data')
def step_generate_mkt_dim_asset_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Status'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_mkt_dim_asset_report(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in mkt_DimAsset_table. Check the report for details."
    )

    print(f"✅ Comparison Report for mkt_DimAsset_table data generated with {mismatch_count} mismatches.")


@when('I compare mkt_DimAssetGroup_table data between "{source_table}" and "{target_table}"')
def step_compare_dim_asset_group_data(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError(
            "No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    context.table_name = "mkt_DimAssetGroup_table"
    context.source_table = source_table
    context.target_table = target_table

    # Perform the comparison using the existing function
    comparison_result = compare_dim_asset_group(conn_gold, cursor_gold)
    context.comparison_result = comparison_result


@then('a comparison report is generated for the mkt_DimAssetGroup_table data')
def step_generate_dim_asset_group_report(context):
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison result not set. Ensure the 'When' step sets context.comparison_result.")

    comparison_df = context.comparison_result
    # Check if there are any mismatches
    mismatch_count = len(comparison_df[comparison_df['Status'] != 'Match'])

    # Generate the HTML report using the existing function
    html_report = generate_dim_asset_group_report(comparison_df)
    save_html_report(html_report)

    # Assert no mismatches for the test to pass
    assert mismatch_count == 0, (
        f"Found {mismatch_count} mismatched records in mkt_DimAssetGroup_table. Check the report for details."
    )

    print(f"✅ Comparison Report for mkt_DimAssetGroup_table data generated with {mismatch_count} mismatches.")


@when('I compare mkt_DimCampaign_table data between "{source_table}" and "{target_table}"')
def step_compare_dim_campaign_data(context, source_table, target_table):
    """Compare mkt_DimCampaign_table data between source and target tables"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if source_table != "Silver.clm.SF_Campaign" or target_table != "mkt.DimCampaign":
        raise ValueError(
            f"Expected source table 'Silver.clm.SF_Campaign' and target table 'mkt.DimCampaign', but got '{source_table}' and '{target_table}'")

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "mkt_DimCampaign_table"
    context.source_table = source_table
    context.target_table = target_table

    # Perform the comparison using the existing function
    comparison_result = compare_mkt_dim_campaign(conn_gold, cursor_gold)
    context.comparison_result = comparison_result

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if comparison_result.empty:
        print(f"⚠️ No data to compare. Validation aborted.")
        context.no_data = True
    else:
        context.no_data = False


@then('a comparison report is generated for the mkt_DimCampaign_table data')
def step_generate_dim_campaign_report(context):
    """Generate a report for the mkt_DimCampaign_table comparison"""
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison results not set. Ensure the 'When' step sets context.comparison_result.")

    # Check if no data was found
    if hasattr(context, 'no_data') and context.no_data:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"mkt_dim_campaign_validation_{timestamp}.html"

    # Generate the HTML report
    html_report = generate_mkt_dim_campaign_report(context.comparison_result)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare mkt_DimContact_table data between "{source_table}" and "{target_table}"')
def step_compare_dim_contact_data(context, source_table, target_table):
    """Compare mkt_DimContact_table data between source and target tables"""
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"

    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    # Validate table names
    if source_table != "Silver.clm.SF_Contact" or target_table != "mkt.DimContact":
        raise ValueError(
            f"Expected source table 'Silver.clm.SF_Contact' and target table 'mkt.DimContact', but got '{source_table}' and '{target_table}'")

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "mkt_DimContact_table"
    context.source_table = source_table
    context.target_table = target_table

    # Perform the comparison using the existing function
    comparison_result = compare_mkt_dim_contact(conn_gold, cursor_gold)
    context.comparison_result = comparison_result

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if comparison_result.empty:
        print(f"⚠️ No data to compare. Validation aborted.")
        context.no_data = True
    else:
        context.no_data = False


@then('a comparison report is generated for the mkt_DimContact_table data')
def step_generate_dim_contact_report(context):
    """Generate a report for the mkt_DimContact_table comparison"""
    if not hasattr(context, 'comparison_result'):
        raise ValueError("Comparison results not set. Ensure the 'When' step sets context.comparison_result.")

    # Check if no data was found
    if hasattr(context, 'no_data') and context.no_data:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"mkt_dim_contact_validation_{timestamp}.html"

    # Generate the HTML report
    html_report = generate_mkt_dim_contact_report(context.comparison_result)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare mkt_DimOrder_table data for {days_back:d} days back')
def step_compare_mkt_dim_order(context, days_back):
    """Compare DimOrder data for a specific number of days back"""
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

    # Fetch and compare data
    context.comparison_result = compare_dim_order_values(
        conn_gold, cursor_gold,
        comparison_date, comparison_date_key
    )

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if context.comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the mkt_DimOrder_table data')
def step_generate_mkt_dim_order_report(context):
    """Generate an HTML report for the DimOrder comparison"""
    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"dim_order_validation_{timestamp}.html"

    # Generate and save report
    html_report = generate_dim_order_report(context.comparison_result, context.comparison_date)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare mkt_fact_lead data for {days_back:d} days back')
def step_compare_mkt_fact_lead(context, days_back):
    """Compare FactLead data for a specific number of days back"""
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

    # Fetch and compare data
    context.comparison_result = compare_fact_lead_values(
        conn_gold, cursor_gold,
        comparison_date, comparison_date_key
    )

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if context.comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the mkt_fact_lead data')
def step_generate_mkt_fact_lead_report(context):
    """Generate an HTML report for the FactLead comparison"""
    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_lead_values_validation_{timestamp}.html"

    # Generate and save report
    html_report = generate_fact_lead_values_report(context.comparison_result, context.comparison_date)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare mkt_fact_order data for {days_back:d} days back')
def step_compare_mkt_fact_order(context, days_back):
    """Compare FactOrder data for a specific number of days back"""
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

    # Fetch and compare data
    context.comparison_result = compare_fact_order_values(
        conn_gold, cursor_gold,
        comparison_date, comparison_date_key
    )

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if context.comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the mkt_fact_order data')
def step_generate_mkt_fact_order_report(context):
    """Generate an HTML report for the FactOrder comparison"""
    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_order_values_validation_{timestamp}.html"

    # Generate and save report
    html_report = generate_fact_order_values_report(context.comparison_result, context.comparison_date)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare mkt_FactSpend_table data for {days_back:d} days back')
def step_compare_mkt_fact_spend(context, days_back):
    """Compare FactSpend data for a specific number of days back"""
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

    # Fetch and compare data
    context.comparison_result = compare_fact_spend(
        conn_gold, cursor_gold,
        comparison_date, comparison_date_key
    )

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if context.comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the mkt_FactSpend_table data')
def step_generate_mkt_fact_spend_report(context):
    """Generate an HTML report for the FactSpend comparison"""
    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_spend_validation_{timestamp}.html"

    # Generate and save report
    html_report = generate_fact_spend_report(context.comparison_result, context.comparison_date)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


# @given('the database connections are established for "{source_layer}" and "{target_layer}" in "{environment}"')
# def step_establish_connections(context, source_layer, target_layer, environment):
#     config = load_config()
#     if source_layer == "prodsql2/prod" :
#         context.conn_source, context.cursor_source = get_sql_connection_source(config)
#     else:
#         context.conn_source, context.cursor_source = get_sql_connection(config, source_layer, environment)
#
#     context.conn_target, context.cursor_target = get_sql_connection(config, target_layer, environment)

@when(
    'I fetch factworkorder data using custom function from "[Gold].[mktstage].[SFData]" and "[Gold].[mkt].[FactWorkOrder]"')
def step_fetch_factworkorder_data(context):
    context.source_data_frame = fetch_factworkorder_source_data(context.conn_source, context.cursor_source)
    context.target_data_frame = fetch_factworkorder_target_data(context.conn_target, context.cursor_target)


@then('the data should match for factWorkOrder source and target')
def compare_data_and_generate_report(context):
    comparison_result = compare_dataframes_after_sort(context.source_data_frame, context.target_data_frame)
    html_report = generate_html_report_only_missing_records(comparison_result)
    save_html_report(html_report)


@when('I compare mkt_ForeCast_table data for {days_back:d} days back')
def step_compare_mkt_forecast(context, days_back):
    """Compare FactForecast data for a specific number of days back"""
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

    # Fetch and compare data
    context.comparison_result = compare_fact_forecast(
        conn_gold, cursor_gold,
        comparison_date, comparison_date_key
    )

    # Store date for report generation
    context.comparison_date = comparison_date
    context.days_back = days_back

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    # Check if we have data to compare
    if context.comparison_result.empty:
        print(f"⚠️ No data to compare for {days_back} days back. Validation aborted.")
        assert False, f"No data to compare for {days_back} days back"


@then('a comparison report is generated for the mkt_ForeCast_table data')
def step_generate_mkt_forecast_report(context):
    """Generate an HTML report for the FactForecast comparison"""
    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"fact_forecast_validation_{timestamp}.html"

    # Generate and save report
    html_report = generate_fact_forecast_report(context.comparison_result, context.comparison_date)
    save_html_report(html_report)

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


@when('I compare mkt_SFData_table data for {days_back:d} days back')
def step_compare_sfdata_table(context, days_back):
    """Compare SFData table data for a specific number of days back"""

    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    # Get connections for Gold and Silver
    gold_key = f"Gold_{environment}"
    silver_key = f"Silver_{environment}"

    if gold_key not in context.connections or silver_key not in context.connections:
        raise ValueError("Connections for Gold and Silver not established.")

    conn_gold, cursor_gold = context.connections[gold_key]
    conn_silver, cursor_silver = context.connections[silver_key]

    # Calculate the comparison date
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")
    print(f"🔹 Comparing data for LeadDate: {comparison_date} (Days back: {days_back})")

    # Record start time for performance tracking
    context.compare_start_time = time.time()

    context.table_name = "mkt_SFData_table"

    # Step 1: Get all LeadIDs for the specified LeadDate
    lead_ids = fetch_all_lead_ids(cursor_gold, comparison_date)
    print(f"Selected {len(lead_ids)} LeadIDs for validation: {lead_ids}")

    if not lead_ids:
        print("Warning: No LeadIDs found for validation on the specified LeadDate")
        context.no_data = True
        return

    # Step 2: Fetch target data
    target_df = fetch_target_data(cursor_gold, lead_ids, comparison_date)
    print(f"Target data shape: {target_df.shape}")

    if target_df.empty:
        print("Warning: No target data found for the selected LeadIDs on the specified LeadDate")
        context.no_data = True
        return

    # Step 3: Fetch source data
    source_df = fetch_source_data(cursor_silver, lead_ids, comparison_date)
    print(f"Source data shape (before filtering): {source_df.shape}")

    if source_df.empty:
        print("Warning: No source data found for the selected LeadIDs on the specified LeadDate")
        context.no_data = True
        return

    # Step 4: Compare data
    merged_df = compare_data(source_df, target_df)
    print(f"Merged comparison data shape: {merged_df.shape}")

    # Step 5: Analyze results
    results = analyze_results(merged_df)
    print(f"Perfect matches: {results['perfect_matches']}")
    print(f"Records with any mismatch: {results['any_mismatch']}")

    # Store results in context for report generation
    context.comparison_results = results
    context.comparison_date = comparison_date
    context.days_back = days_back
    context.no_data = False

    # Log completion
    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")


@then('a comparison report is generated for the mkt_SFData_table data')
def step_generate_sfdata_report(context):
    """Generate a report for the SFData table comparison"""
    if not hasattr(context, 'comparison_results'):
        raise ValueError("Comparison results not set. Ensure the 'When' step sets context.comparison_results.")

    # Check if no data was found
    if hasattr(context, 'no_data') and context.no_data:
        print("⚠️ No data to compare. Skipping report generation.")
        return

    # Record start time for performance tracking
    context.report_start_time = time.time()

    # Generate timestamp for report filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"sfdata_validation_{timestamp}.html"

    # Generate the HTML report
    html_report = generate_sfdata_html_report(context.comparison_results)
    save_html_report(html_report)

    # Print mismatches but don't fail the test
    if context.comparison_results['any_mismatch'] > 0:
        print(
            f"Found {context.comparison_results['any_mismatch']} mismatched records in mkt_SFData_table. Check the report for details.")

    # Log completion
    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    # Calculate and log total execution time
    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")


def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}

def fetch_all_lead_ids(cursor, comparison_date):
    """Fetch all LeadIDs from the target table for the specified LeadDate"""
    query = """
        SELECT DISTINCT LeadID 
        FROM mktstage.SFData
        WHERE CAST(LeadDate AS DATE) = ?;
    """
    cursor.execute(query, (comparison_date,))
    lead_ids = [row[0] for row in cursor.fetchall()]
    print(f"🔍 Number of distinct LeadIDs fetched: {len(lead_ids)}")
    return lead_ids

def fetch_target_data(cursor, lead_ids, comparison_date):
    """Fetch target data from mktstage.SFData for the specified LeadDate"""
    if not lead_ids:
        return pd.DataFrame()

    # Build the query safely
    placeholders = ",".join(["?" for _ in lead_ids])
    query = f"""
        SELECT 
            LeadID,
            LeadChannel,
            LeadSubChannel,
            LeadType,
            LeadSocialMedia,
            LeadDate,
            LeadStatus,
            LeadDisposition,
            LeadCampaign,
            LeadOrigin,
            ContactID,
            OrderID,
            WorkOrderID,
            SF_ProductName,
            UTMCampaign
        FROM mktstage.SFData
        WHERE LeadID IN ({placeholders})
        AND CAST(LeadDate AS DATE) = ?
    """
    # Add the comparison_date to the parameters
    cursor.execute(query, lead_ids + [comparison_date])

    # Get column names from cursor description
    columns = [column[0] for column in cursor.description]

    # Fetch all rows and convert to list of lists
    rows = []
    for row in cursor.fetchall():
        rows.append(list(row))

    print(f"Debug: Fetched {len(rows)} rows with {len(columns)} columns each")
    if rows:
        print("First row sample:", rows[0])

    # Create DataFrame with explicit data and columns
    return pd.DataFrame(rows, columns=columns).add_suffix('_Target')

def fetch_source_data(cursor, lead_ids, comparison_date):
    """Fetch source data from Silver tables for the specified LeadDate"""
    if not lead_ids:
        return pd.DataFrame()

    placeholders = ",".join(["?" for _ in lead_ids])
    query = f"""
    WITH PCAD AS (
        SELECT 
            PCA_Date = ISNULL(c.Certified_On__c, fi.FirstInstall),
            c.Id
        FROM Silver.clm.SF_Contact AS c
        LEFT JOIN (
            SELECT 
                ContactId AS SFContactID,
                CAST(MIN(DateCreated__c) AS DATE) AS FirstInstall
            FROM Silver.clm.SF_Asset
            GROUP BY ContactId
        ) fi ON fi.SFContactID = c.Id
    ),
    WOO AS (
        SELECT 
            WorkOrderOccurrence,
            ContactId
        FROM (
            SELECT 
                wo.ContactId,
                WorkOrderOccurrence = ROW_NUMBER() OVER (
                    PARTITION BY wo.ContactId 
                    ORDER BY 
                        CASE 
                            WHEN UPPER(wo.Service_Request_Type__c) = 'INSTALL AND TRAINING'
                                AND wo.Order__c IS NOT NULL
                                THEN 'Yes'
                            ELSE 'No'
                        END DESC,
                        CASE 
                            WHEN UPPER(wo.[Status]) = 'COMPLETED' THEN 1
                            WHEN UPPER(wo.[Status]) = 'RESCHEDULED' THEN 3
                            WHEN UPPER(wo.[Status]) LIKE '%CANCEL%' THEN 3
                            ELSE 2
                        END,
                        wo.EndDate
                )
            FROM Silver.clm.SF_WorkOrder wo
            WHERE ContactId IS NOT NULL
        ) a
        WHERE WorkOrderOccurrence = 1
    )
    SELECT 
        L.Id AS LeadID,
        L.Channel__c AS LeadChannel,
        L.Sub_Channel__c AS LeadSubChannel,
        P.[Type] AS LeadType,
        P.Social_Media_Platform__c AS LeadSocialMedia,
        CAST(L.CreatedDate AS DATE) AS LeadDate,
        L.[Status] AS LeadStatus,
        L.Lead_Disposition__c AS LeadDisposition,
        L.Campaign__c AS LeadCampaign,
        L.Lead_Origin__c AS LeadOrigin,
        C.Id AS ContactID,
        O.Id AS OrderID,
        W.Id AS WorkOrderID,
        X.[Description] AS SF_ProductName,
        L.utm_campaign__c AS UTMCampaign,
        ROW_NUMBER() OVER (PARTITION BY L.Id ORDER BY L.CreatedDate ASC) AS RANK_ROW
    FROM Silver.clm.SF_Lead AS L
    LEFT JOIN Silver.clm.SF_Contact AS C ON L.ConvertedContactId = C.Id
    LEFT JOIN Silver.clm.SF_WorkOrder AS W ON L.ConvertedContactId = W.ContactId
        AND (UPPER(W.Service_Request_Type__c) = 'INSTALL AND TRAINING' OR W.Service_Request_Type__c IS NULL)
    LEFT JOIN Silver.clm.SF_Order AS O ON W.Order__c = O.Id
    LEFT JOIN Silver.clm.SF_OrderItem AS OI ON O.Id = OI.OrderId
    LEFT JOIN Silver.clm.SF_Product2 AS X ON OI.Product2Id = X.Id
    LEFT JOIN Silver.clm.SF_Campaign AS P ON L.Campaign__c = P.Id
    LEFT JOIN PCAD AS pcad ON pcad.Id = C.Id
    LEFT JOIN WOO AS woo ON woo.ContactId = C.Id
    WHERE L.Id IN ({placeholders})
    AND CAST(L.CreatedDate AS DATE) = ?
    AND L.CreatedDate >= '2019-12-31 23:59:59.99'
    AND UPPER(L.Channel__c) = 'MARKETING'
    """
    # Add the comparison_date to the parameters
    cursor.execute(query, lead_ids + [comparison_date])

    # Get column names from cursor description
    columns = [column[0] for column in cursor.description]

    # Fetch all rows and convert to list of lists
    rows = []
    for row in cursor.fetchall():
        rows.append(list(row))

    print(f"Source data: {len(rows)} rows with {len(columns)} columns")
    if rows:
        print("First source row:", rows[0])

    return pd.DataFrame(rows, columns=columns).add_suffix('_Source')

def compare_data(source_df, target_df):
    """Compare source and target data"""
    if source_df.empty or target_df.empty:
        print("Warning: Empty source or target data in comparison")
        return pd.DataFrame()

    # Filter source to only include RANK_ROW = 1 (same logic as ETL)
    source_df = source_df[source_df['RANK_ROW_Source'] == 1].copy()

    # Remove suffix from LeadID for merging
    source_df['LeadID'] = source_df['LeadID_Source']
    target_df['LeadID'] = target_df['LeadID_Target']

    # Merge source and target data
    merged_df = source_df.merge(target_df, on='LeadID', how='outer')

    # Handle missing values
    for col in merged_df.columns:
        if col.endswith('_Source') or col.endswith('_Target'):
            merged_df[col] = merged_df[col].fillna('MISSING')

    # Add match columns for all fields
    comparison_fields = [
        'LeadChannel', 'LeadSubChannel', 'LeadType', 'LeadSocialMedia',
        'LeadDate', 'LeadStatus', 'LeadDisposition', 'LeadCampaign',
        'LeadOrigin', 'ContactID', 'OrderID', 'WorkOrderID',
        'SF_ProductName', 'UTMCampaign'
    ]

    for field in comparison_fields:
        source_col = f"{field}_Source"
        target_col = f"{field}_Target"
        match_col = f"{field}_Match"

        merged_df[match_col] = (
                (merged_df[source_col] == merged_df[target_col]) |
                ((merged_df[source_col] == 'MISSING') &
                 (merged_df[target_col] == 'MISSING'))
        )

    return merged_df

def analyze_results(merged_df):
    """Analyze comparison results"""
    if merged_df.empty:
        print("Warning: Empty merged DataFrame in analysis")
        return {
            'perfect_matches': 0,
            'any_mismatch': 0,
            'mismatch_ids': [],
            'field_stats': {},
            'comparison_data': pd.DataFrame()
        }

    comparison_fields = [col for col in merged_df.columns if col.endswith('_Match')]

    # Count fully matching records (all fields match)
    perfect_matches = merged_df[merged_df[comparison_fields].all(axis=1)].shape[0]

    # Count records with any mismatch
    any_mismatch = merged_df.shape[0] - perfect_matches

    # Get list of LeadIDs with mismatches
    mismatch_ids = merged_df[~merged_df[comparison_fields].all(axis=1)]['LeadID'].unique().tolist()

    # Calculate match percentage for each field
    field_stats = {}
    for field in comparison_fields:
        match_count = merged_df[field].sum()
        total = merged_df.shape[0]
        field_stats[field.replace('_Match', '')] = {
            'match_count': match_count,
            'match_percentage': round((match_count / total) * 100, 2) if total > 0 else 0
        }

    return {
        'perfect_matches': perfect_matches,
        'any_mismatch': any_mismatch,
        'mismatch_ids': mismatch_ids,
        'field_stats': field_stats,
        'comparison_data': merged_df
    }
