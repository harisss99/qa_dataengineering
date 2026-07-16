from behave import given, when, then
from utils.utils import *
from html_report_generator import *

@when('I fetch UPS full data from "{source_table}" and "{target_table}"')
def step_fetch_ups_data(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source_table values and their corresponding UPS fetch functions
    source_table_function_map = {
        "[ADF].[Staging].[UPS_QuantumView_Delivery]": fetch_UPS_QuantumView_Delivery_data,
        "[ADF].[Staging].[UPS_QuantumView_Exception]": fetch_UPS_QuantumView_Exception_data,
        "[ADF].[Staging].[UPS_QuantumView_Generic]": fetch_UPS_QuantumView_Generic_data,
        "[ADF].[Staging].[UPS_QuantumView_Manifest]": fetch_UPS_QuantumView_Manifest_data,
        "[ADF].[Staging].[UPS_QuantumView_Origin]": fetch_UPS_QuantumView_Origin_data,
        "[ADF].[Staging].[UPS_InvoiceDetail]": fetch_UPS_InvoiceDetail_data,
        "[ADF].[Staging].[UPS_InvoiceAggregated]": fetch_UPS_InvoiceAggregated_data,
        "[ADF].[Staging].[UPS_Tracking]": fetch_UPS_Tracking_data
    }

    target_table_function_map = {
        "[ups].[UPS_QuantumView_Delivery_Historical]": fetch_UPS_QuantumView_Delivery_data,
        "[ups].[UPS_QuantumView_Exception_Historical]": fetch_UPS_QuantumView_Exception_data,
        "[ups].[UPS_QuantumView_Generic_Historical]": fetch_UPS_QuantumView_Generic_data,
        "[ups].[UPS_QuantumView_Manifest_Historical]": fetch_UPS_QuantumView_Manifest_data,
        "[ups].[UPS_QuantumView_Origin_Historical]": fetch_UPS_QuantumView_Origin_data,
        "[ups].[UPS_InvoiceDetail]": fetch_UPS_InvoiceDetail_data,
        "[ups].[UPS_InvoiceAggregated]": fetch_UPS_InvoiceAggregated_data,
        "[ups].[UPS_Tracking]": fetch_UPS_Tracking_data
    }

    # Attempt to get the function based on source_table
    source_fetch_function = source_table_function_map.get(source_table)
    target_fetch_function = target_table_function_map.get(target_table)

    if source_fetch_function:
        context.source_data_frame = source_fetch_function(conn_source, cursor_source, source_table)
    else:
        raise ValueError(f"No custom fetch function found for source_table: '{source_table}'")

    if target_fetch_function:
        context.target_data_frame = target_fetch_function(conn_target, cursor_target, target_table)
    else:
        raise ValueError(f"No custom fetch function found for target_table: '{target_table}'")

    context.source_table = source_table
    context.target_table = target_table

@then('the ups table full data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame)
    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)