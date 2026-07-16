from behave import given, when, then
from html_report_generator import generate_html_report, save_html_report
from utils.utils import *
@when('I fetch full data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_full_data_from_table(source_table, conn_source, cursor_source)

    context.target_data_frame = fetch_full_data_from_table(target_table, conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table

@when('I fetch datewise data from "{source_table}" and "{target_table}" with respect to column "{column_name}" for {days_ago} days ago')
def step_compare_data_days_ago(context, source_table, target_table, column_name, days_ago):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_data_days_ago_from_table(source_table, column_name, days_ago, conn_source, cursor_source)
    context.target_data_frame = fetch_data_days_ago_from_table(target_table, column_name, days_ago, conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table


@when('I fetch full data for "{date}" from "{source_table}" and "{target_table}"')
def step_compare_data_for_date(context, source_table, target_table, date):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source_table values and their corresponding functions
    source_table_function_map = {
        "[SalesForce].[dbo].[SF_Contact]": fetch_contact_billing_data_source,
        "[SalesForce].[dbo].[SF_Asset]": fetch_asset_billing_data_source
    }

    target_table_function_map = {
        "[Bronze].[salesforcebilling].[Contact]": fetch_contact_billing_data_bronze,
        "[Bronze].[salesforcebilling].[Asset]": fetch_asset_billing_data_bronze
    }
    # Attempt to get the function based on source_table
    source_fetch_function = source_table_function_map.get(source_table)
    target_fetch_function = target_table_function_map.get(target_table)

    if source_fetch_function:
        context.source_data_frame = source_fetch_function(conn_source, cursor_source, date)
    else:
        raise ValueError(f"No custom fetch function found for source_table: '{source_table}'")

    if target_fetch_function:
        context.target_data_frame = target_fetch_function(conn_target, cursor_target, date)
    else:
        raise ValueError(f"No custom fetch function found for target_table: '{target_table}'")

    context.source_table = source_table
    context.target_table = target_table

@then('the data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes(context.source_data_frame, context.target_data_frame)

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@then('the full data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes_after_sort_by_Id(context.source_data_frame, context.target_data_frame)

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@when('I fetch Id data for "{date}" from "{source_table}" and "{target_table}"')
def step_compare_data_days_ago(context, source_table, target_table, date):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source_table values and their corresponding functions
    source_table_function_map = {
        "[SalesForce].[dbo].[SF_Contact]": fetch_contact_id_data_source,
        "[SalesForce].[dbo].[SF_Asset]": fetch_id_data_source,
        "[SalesForce].[dbo].[SF_Addresses__c]": fetch_address_id_data_source,
        "[SalesForce].[dbo].[SF_RecordType]": fetch_recordtype_id_data_source
    }

    target_table_function_map = {
        "[Bronze].[salesforcebilling].[Contact]": fetch_contact_id_data_target,
        "[Bronze].[salesforcebilling].[Asset]": fetch_id_data_target,
        "[Bronze].[salesforcebilling].[Addresses__c]": fetch_address_id_data_target,
        "[Bronze].[salesforcebilling].[RecordType]": fetch_recordtype_id_data_target
    }
    # Attempt to get the function based on source_table
    source_fetch_function = source_table_function_map.get(source_table)
    target_fetch_function = target_table_function_map.get(target_table)

    if source_fetch_function:
        context.source_data_frame = source_fetch_function(conn_source, cursor_source, source_table, date)
    else:
        raise ValueError(f"No custom fetch function found for source_table: '{source_table}'")

    if target_fetch_function:
        context.target_data_frame = target_fetch_function(conn_target, cursor_target, target_table, date)
    else:
        raise ValueError(f"No custom fetch function found for target_table: '{target_table}'")

    context.source_table = source_table
    context.target_table = target_table

def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}

@when('I fetch full billing sf recordtype data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_sf_recordtype_data( conn_source, cursor_source, source_table)

    context.target_data_frame = fetch_sf_recordtype_data( conn_target, cursor_target, target_table)

    context.source_table = source_table
    context.target_table = target_table

@then('the full billing sf data should match with key column {key_column}')
def step_compare_data(context, key_column):

    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame , key_column)

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@when('I fetch full billing sf asset data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_sf_asset_data( conn_source, cursor_source, source_table)

    context.target_data_frame = fetch_sf_asset_data( conn_target, cursor_target, target_table)

    context.source_table = source_table
    context.target_table = target_table

@when('I fetch full billing sf contact data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_sf_contact_data( conn_source, cursor_source, source_table)

    context.target_data_frame = fetch_sf_contact_data( conn_target, cursor_target, target_table)

    context.source_table = source_table
    context.target_table = target_table

@when('I fetch full billing sf assethistory data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_sf_assethistory_data( conn_source, cursor_source, source_table)

    context.target_data_frame = fetch_sf_assethistory_data( conn_target, cursor_target, target_table)

    context.source_table = source_table
    context.target_table = target_table

@when('I fetch full billing sf contacthistory data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_sf_contacthistory_data( conn_source, cursor_source, source_table)

    context.target_data_frame = fetch_sf_contacthistory_data_target( conn_target, cursor_target, target_table)

    context.source_table = source_table
    context.target_table = target_table