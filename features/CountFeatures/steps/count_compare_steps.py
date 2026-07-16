from behave import given, when, then
from sql_connections.fabric_sql_connection import get_sql_connection, load_config
from utils.utils import *
from html_report_generator import *
import datetime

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


@when('I compare total counts between "{source_table}" and "{target_table}"')
def step_compare_total_counts(context, source_table, target_table):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"
    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    if source_table == "[Gold].[mktstage].[SFData]" and target_table == "[Gold].[mktstage].[FactWorkOrder]":
        context.source_count = fetch_total_factworkorder_source_count(source_table, conn_gold, cursor_gold)
    else:
        # Fetch total counts using utility function
        context.source_count = fetch_total_count(source_table, conn_gold, cursor_gold)
    context.target_count = fetch_total_count(target_table, conn_gold, cursor_gold)

    context.source_table = source_table
    context.target_table = target_table

@when('I compare counts between "{source_table}" with source date column "{source_date_column}" and "{target_table}" with target date column "{target_date_column}" on {days_back} days back')
def step_compare_counts_on_date(context, source_table, source_date_column, target_table, target_date_column, days_back):
    if not hasattr(context, 'current_environment'):
        raise ValueError("No environment specified. Use 'Given the database connections are established for' first.")

    environment = context.current_environment

    gold_key = f"Gold_{environment}"
    if gold_key not in context.connections:
        raise ValueError("Connection for Gold not established.")

    conn_gold, cursor_gold = context.connections[gold_key]

    # Calculate the comparison date (X days back)
    days_back = int(days_back)
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).strftime("%Y-%m-%d")

    # Define key-based date columns (e.g., LeadDateKey, OrderDateKey)
    key_columns = ["LeadDateKey", "OrderDateKey"]

    # Fetch counts using utility function
    context.source_count = fetch_count_by_date(
        source_table, source_date_column, comparison_date, conn_gold, cursor_gold,
        is_key_column=source_date_column in key_columns
    )
    context.target_count = fetch_count_by_date(
        target_table, target_date_column, comparison_date, conn_gold, cursor_gold,
        is_key_column=target_date_column in key_columns
    )

    context.source_table = source_table
    context.target_table = target_table
    context.comparison_date = comparison_date

@then('A report is generated for the overall count comparison between two tables')
def step_generate_count_report(context):
    # Generate the HTML report using the template function
    html_content = generate_count_report_html(
        source_table=context.source_table,
        target_table=context.target_table,
        source_count=context.source_count,
        target_count=context.target_count
    )
    save_html_report(html_content)
    context.html_report = html_content


@then('A report is generated for the count comparison between two tables on specific date')
def step_generate_count_report_with_date(context):
    if not hasattr(context, 'comparison_date'):
        raise ValueError("Comparison date not set. Ensure the 'When' step sets context.comparison_date.")

    # Generate the HTML report using the template function
    html_content = generate_count_report_with_date_html(
        source_table=context.source_table,
        target_table=context.target_table,
        source_count=context.source_count,
        target_count=context.target_count,
        comparison_date=context.comparison_date
    )
    save_html_report(html_content)
    context.html_report = html_content


@when('I compare counts between "{source_table}" with date column "{source_date_column}" and "{target_table}" with date column "{target_date_column}" with PST conversion {pst_conversion}')
def step_compare_counts_for_all_dates(context, source_table, source_date_column, target_table, target_date_column, pst_conversion):
    # Try to get the environment; if not set, infer it or set a default
    if not hasattr(context, 'current_environment'):
        # Infer environment from the scenario if possible (e.g., from previous Given step)
        # For "prodsql2/prod" and "bronze" in "fabric_test", we know the environment is "fabric_test"
        if hasattr(context, 'conn_source') and hasattr(context, 'conn_target'):
            context.current_environment = "fabric_test"  # Hardcode based on Given step
        else:
            raise ValueError("No environment specified and cannot infer. Use a valid 'Given the database connections' step first.")

    environment = context.current_environment

    # Try to get Gold connection from context.connections; fall back to conn_source if not available
    gold_key = f"Gold_{environment}"
    if hasattr(context, 'connections') and gold_key in context.connections:
        conn_gold, cursor_gold = context.connections[gold_key]
    else:
        # Fall back to conn_source (set by "prodsql2/prod" Given step)
        if hasattr(context, 'conn_source') and hasattr(context, 'cursor_source'):
            conn_gold, cursor_gold = context.conn_source, context.cursor_source
        else:
            raise ValueError(f"Connection for Gold not established, and no fallback conn_source available.")

    # Define column name for counts
    count_column = "AssetCount"

    # Fetch data for all dates with PST handling on target
    context.source_data = fetch_datewise_counts_isolated(
        table_name=source_table,
        date_column=source_date_column,
        conn=conn_gold,
        cursor=cursor_gold,
        timezone_conversion=False  # No PST conversion for source
    )

    # For target, use conn_target if available (for "prodsql2/prod" Given step), otherwise use conn_gold
    conn_target = context.conn_target if hasattr(context, 'conn_target') else conn_gold
    cursor_target = context.cursor_target if hasattr(context, 'cursor_target') else cursor_gold

    context.target_data = fetch_datewise_counts_isolated(
        table_name=target_table,
        date_column=target_date_column,
        conn=conn_target,
        cursor=cursor_target,
        timezone_conversion=pst_conversion == "true"  # PST conversion for target based on parameter
    )

    # Compare the data using isolated function
    comparison_result = compare_counts_isolated(context.source_data, context.target_data, count_column, source_date_column=source_date_column, target_date_column=target_date_column)

    # Store results in context for the report
    context.comparison_df = comparison_result
    context.source_table = source_table
    context.target_table = target_table
    context.source_date_column = source_date_column
    context.target_date_column = target_date_column


@then('A report is generated for the count comparison between two tables for each date')
def step_generate_count_report_for_all_dates(context):
    if not hasattr(context, 'comparison_df'):
        raise ValueError("Comparison DataFrame not set. Ensure the 'When' step sets context.comparison_df.")

    # Generate the HTML report using the isolated function
    html_content = generate_count_report_isolated(
        comparison_df=context.comparison_df,
        table1_name=context.source_table,
        table2_name=context.target_table,
        source_date_column=context.source_date_column,
        target_date_column=context.target_date_column
    )
    save_html_report(html_content)
    context.html_report = html_content
    print("✅ Count Comparison Report generated successfully.")


def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}


from behave import given, when, then
from sql_connections.prod_sql2_connection import get_sql_connection as get_prodsql2_connection, load_config as load_prodsql2_config
from sql_connections.fabric_sql_connection import get_sql_connection as get_fabric_connection, load_config as load_fabric_config
from utils.utils import fetch_total_count
from html_report_generator import generate_count_report_html, save_html_report

@given('separate DB connections are established to source "{source_env}" and to target layer "{target_layer}" in environment "{target_env}"')
def step_establish_ringcentral_connections(context, source_env, target_layer, target_env):
    source_conn_name, source_environment = source_env.split('/')

    # Connect to prodsql2
    if source_conn_name == "prodsql2":
        config_source = load_prodsql2_config()
        context.conn_source, context.cursor_source = get_prodsql2_connection(config_source)
    else:
        raise ValueError(f"Unsupported source connection name: {source_conn_name}")

    # Connect to Fabric
    config_target = load_fabric_config()
    context.conn_target, context.cursor_target = get_fabric_connection(config_target, target_layer, target_env)

@when('row counts are retrieved for source table "{source_table}" and target table "{target_table}"')
def step_fetch_counts_ringcentral(context, source_table, target_table):
    context.source_count = fetch_total_count(source_table, context.conn_source, context.cursor_source)
    context.target_count = fetch_total_count(target_table, context.conn_target, context.cursor_target)
    context.source_table = source_table
    context.target_table = target_table

@then('generate a count comparison report between the source and target tables')
def step_generate_ringcentral_report(context):
    html_content = generate_count_report_html(
        source_table=context.source_table,
        target_table=context.target_table,
        source_count=context.source_count,
        target_count=context.target_count
    )
    save_html_report(html_content)
    print("✅ RingCentral count comparison report generated.")




@when('I compare counts between the RC tables "{source_table}" with date column "{source_date_column}" and "{target_table}" with date column "{target_date_column}"')
def step_compare_datewise_counts_rc(context, source_table, source_date_column, target_table, target_date_column):
    context.source_table = source_table
    context.target_table = target_table

    source_df = fetch_datewise_counts(source_table, source_date_column, context.conn_source, context.cursor_source)
    target_df = fetch_datewise_counts(target_table, target_date_column, context.conn_target, context.cursor_target)

    comparison_df = pd.merge(
        source_df, target_df,
        on='Date',
        how='outer',
        suffixes=('_source', '_target')
    ).fillna(0)
    comparison_df['Mismatch'] = comparison_df['Count_source'] != comparison_df['Count_target']

    context.comparison_df = comparison_df

from html_report_generator import get_safe_filename
@then('A report is generated for the datewise row count comparison between two RC tables')
def step_generate_datewise_rc_report(context):
    if not hasattr(context, 'comparison_df'):
        raise ValueError("Comparison DataFrame not set. Ensure the 'When' step sets context.comparison_df.")

    html_content = generate_datewise_count_report_html(
        context.comparison_df,
        context.source_table,
        context.target_table
    )
    filename = get_safe_filename(context.source_table)
    save_html_report(html_content)
    print(f"✅ Datewise RingCentral count comparison report generated and saved as {filename}")
