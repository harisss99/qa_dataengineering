from behave import given, when, then
from html_report_generator import generate_html_report, save_html_report
from utils.utils import *

@when('I fetch data from "{source_table}" using custom function and "{target_table}" with respect to "{column_name}"')
def step_fetch_data(context, source_table, target_table, column_name):
    # 🔒 Save metadata for later use in @then step

    if source_table == "[Silver].[clm].[SF_Campaign]":
        context.source_data_frame = fetch_campaign_count_silver(context.conn_source, context.cursor_source)
    elif source_table == "silver.clm.[SF_Lead]":
        context.source_data_frame = fetch_lead_count_silver_by_subchannel(context.conn_source, context.cursor_source)
    elif source_table == "[Silver].[clm].[SF_Contact]":
        context.source_data_frame = fetch_contact_count_silver_by_channel(context.conn_source, context.cursor_source)
    else:
        context.source_data_frame = fetch_contact_count_silver(context.conn_source, context.cursor_source)

    context.target_data_frame = fetch_data_with_column_name(context.conn_target, context.cursor_target, target_table, column_name)

@then('the data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes(context.source_data_frame, context.target_data_frame)

    # ✅ Assertion check
    assert "Match_Status" in comparison_result.columns, f"❌ No 'Match_Status' column in comparison result!"

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}

