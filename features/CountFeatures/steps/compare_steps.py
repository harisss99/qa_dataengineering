from behave import given, when, then
from sql_connections.fabric_sql_connection import get_sql_connection, load_config
from sql_connections.prod_sql2_connection import get_sql_connection as get_sql_connection_source
from html_report_generator import generate_html_report_with_template, save_html_report
from utils.utils import fetch_datewise_data, compare_data

@given('the database connections are established for "{source_layer}" and "{target_layer}" in "{environment}"')
def step_establish_connections(context, source_layer, target_layer, environment):
    config = load_config()
    if source_layer == "prodsql2/prod" :
        context.conn_source, context.cursor_source = get_sql_connection_source(config)
    else:
        context.conn_source, context.cursor_source = get_sql_connection(config, source_layer, environment)

    context.conn_target, context.cursor_target = get_sql_connection(config, target_layer, environment)

@when('I fetch data from "{source_table}" and "{target_table}" with respect to "{column_name}"')
def step_fetch_data(context, source_table, target_table, column_name):
    # 🔒 Save metadata for later use in @then step
    context.source_table = source_table
    context.target_table = target_table
    context.column_name = column_name
    timezone_conversion = source_table.startswith("Bronze.") or source_table.startswith("[Bronze].")

    context.source_data = fetch_datewise_data(source_table, column_name, context.conn_source, context.cursor_source,
                                              timezone_conversion=timezone_conversion)
    context.target_data = fetch_datewise_data(target_table, column_name, context.conn_target, context.cursor_target)

@then('the data should match for column "{column_name}"')
def step_compare_data(context, column_name):
    # ✅ Data compare karo
    comparison_result = compare_data(context.source_data, context.target_data, column_name)

    # ✅ Save comparison result in context
    context.comparison_result = comparison_result

    # ✅ Print debugging info
    print("\n=== DEBUG: Comparison Result ===")
    print(comparison_result)
    print("================================\n")

    # ✅ Assertion check
    assert "Match" in comparison_result.columns, f"❌ No 'Match' column in comparison result!"
    assert comparison_result["Match"].all(), f"❌ Data mismatch found for {column_name}!"

    # ✅ Custom HTML Report Generate Karo
    html_report = generate_html_report_with_template(comparison_result, context.source_table,
                                                     context.target_table
                                                     )
    save_html_report(html_report)

def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}

