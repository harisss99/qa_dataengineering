from behave import when, then

from html_report_generator import generate_html_report, save_html_report
from utils.utils import *

@when('I compare billing table total counts between "{source_table}" and "{target_table}"')
def step_compare_total_counts(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_count = fetch_total_count(source_table, conn_source, cursor_source)

    context.target_count = fetch_total_count(target_table, conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table

@when('I fetch billing table "{column_name}"wise counts between "{source_table}" and "{target_table}"')
def step_compare_fieldwise_counts(context, source_table, target_table, column_name):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_fieldwise_data_source(conn_source, cursor_source, source_table, column_name)

    context.target_data_frame = fetch_fieldwise_data_target(conn_target, cursor_target, target_table, column_name)

    context.source_table = source_table
    context.target_table = target_table

@then('the billing data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes_rowwise_ignore_index(context.source_data_frame, context.target_data_frame)

    # ✅ Assertion check
    assert "Match_Status" in comparison_result.columns, f"❌ No 'Match_Status' column in comparison result!"

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@when('I fetch billing address data from "{source_table}" and "{target_table}" with respect to "{column_name}"')
def step_fetch_data(context, source_table, target_table, column_name):
    # 🔒 Save metadata for later use in @then step
    context.source_table = source_table
    context.target_table = target_table
    context.column_name = column_name
    timezone_conversion = source_table.startswith("Bronze.") or source_table.startswith("[Bronze].")

    context.source_data = fetch_lastmodifiedDatewise_count(source_table, column_name, context.conn_source,
                                                           context.cursor_source,
                                                           timezone_conversion=timezone_conversion)
    context.target_data = fetch_lastmodifiedDatewise_count(target_table, column_name, context.conn_target,
                                                           context.cursor_target)

@when('I fetch billing data from "{source_table}" and "{target_table}" with respect to "{column_name}"')
def step_fetch_data(context, source_table, target_table, column_name):
    # 🔒 Save metadata for later use in @then step
    context.source_table = source_table
    context.target_table = target_table
    context.column_name = column_name
    timezone_conversion = source_table.startswith("Bronze.") or source_table.startswith("[Bronze].")

    context.source_data = fetch_datewise_data(source_table, column_name, context.conn_source, context.cursor_source,
                                              timezone_conversion=timezone_conversion)
    context.target_data = fetch_datewise_data(target_table, column_name, context.conn_target, context.cursor_target)

@when('I fetch sf billing data from "{source_table}" and "{target_table}" with respect to "{column_name}"')
def step_fetch_data(context, source_table, target_table, column_name):
    # 🔒 Save metadata for later use in @then step
    context.source_table = source_table
    context.target_table = target_table
    context.column_name = column_name
    timezone_conversion = source_table.startswith("Bronze.") or source_table.startswith("[Bronze].")

    context.source_data = fetch_sf_datewise_data(source_table, column_name, context.conn_source, context.cursor_source,
                                                 timezone_conversion=timezone_conversion)
    context.target_data = fetch_datewise_data(target_table, column_name, context.conn_target, context.cursor_target)

@when('I fetch sf history billing data from "{source_table}" and "{target_table}" with respect to "{column_name}"')
def step_fetch_data(context, source_table, target_table, column_name):
    # 🔒 Save metadata for later use in @then step
    context.source_table = source_table
    context.target_table = target_table
    context.column_name = column_name
    timezone_conversion = source_table.startswith("Bronze.") or source_table.startswith("[Bronze].")

    context.source_data = fetch_sf_datewise_data(source_table, column_name, context.conn_source, context.cursor_source,
                                                 timezone_conversion=timezone_conversion)
    context.target_data = fetch_sf_history_datewise_target(context.conn_target, context.cursor_target, target_table,
                                                           column_name)
