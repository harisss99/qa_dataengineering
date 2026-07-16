from behave import given, when, then
from utils.utils import *
from html_report_generator import generate_html_report, save_billing_disposition_html_report

@when('I fetch disposition datetime data from "{source_table}" and "{target_table}" from {start_date} to {end_date} for {disposition_name}')
def step_compare_full_data(context, source_table, target_table, start_date, end_date, disposition_name):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_billing_calldetails_data_dispositions(conn_source, cursor_source, start_date, end_date, disposition_name)

    context.target_data_frame = fetch_billing_cleanse_disposition_data(conn_target, cursor_target, start_date, end_date, disposition_name)

    context.source_table = source_table
    context.target_table = target_table
    context.start_date = start_date
    context.end_date = end_date
    context.disposition_name = disposition_name

@when('I fetch disposition seconds and minutes data from "{source_table}" and "{target_table}" from {start_date} to {end_date} for {disposition_name}')
def step_compare_full_data(context, source_table, target_table, start_date, end_date, disposition_name):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_billing_calldetails_data_seconds_minutes(conn_source, cursor_source, start_date, end_date, disposition_name)

    context.target_data_frame = fetch_billing_cleanse_disposition_seconds_minutes(conn_target, cursor_target, start_date, end_date, disposition_name)

    context.source_table = source_table
    context.target_table = target_table
    context.start_date = start_date
    context.end_date = end_date
    context.disposition_name = disposition_name

@then('the billing disposition table full data should match')
def step_compare_data(context):

    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame )

    html_report = generate_html_report(comparison_result)
    save_billing_disposition_html_report(html_report)

@then('the billing disposition table full data should match with key column {key_column}')
def step_compare_data(context,key_column):

    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame, key_column )

    html_report = generate_html_report(comparison_result)
    save_billing_disposition_html_report(html_report)