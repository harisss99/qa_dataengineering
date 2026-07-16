from behave import when, then
from utils.utils import *
from html_report_generator import *


@when('I fetch provoke bandwidth full data from "{source_table}" and "{target_table}"')
def step_fetch_provoke_bandwidth_data(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source table values and their corresponding functions
    source_table_function_map = {
        "[Bandwidth].[stage].[AlternateE911]": fetch_AlternateE911_data,
        "[Bandwidth].[stage].[BillingDataReport]": fetch_BillingDataReport_data,
        "[Bandwidth].[stage].[DisconnectedNumberDetails]": fetch_DisconnectedNumberDetails_data,
        "[Bandwidth].[stage].[Inventory]": fetch_Inventory_data,
        "[Bandwidth].[stage].[NewNumberDetails]": fetch_NewNumberDetails_data,
        "[Bandwidth].[stage].[PhoneNumberDetails]": fetch_PhoneNumberDetails_data,
        "[Bandwidth].[stage].[PortInOrders]": fetch_PortInOrders_data,
        "[Bandwidth].[stage].[PortOutOrders]": fetch_PortOutOrders_data
    }

    # Define a mapping between target table values and their corresponding functions
    target_table_function_map = {
        "Bronze.[Bandwidth].[AlternateE911]": fetch_AlternateE911_data,
        "Bronze.[Bandwidth].[BillingDataReport]": fetch_BillingDataReport_data,
        "Bronze.[Bandwidth].[DisconnectedNumberDetails]": fetch_DisconnectedNumberDetails_data,
        "Bronze.[Bandwidth].[Inventory]": fetch_Inventory_data,
        "Bronze.[Bandwidth].[NewNumberDetails]": fetch_NewNumberDetails_data,
        "Bronze.[Bandwidth].[PhoneNumberDetails]": fetch_PhoneNumberDetails_data,
        "Bronze.[Bandwidth].[PortInOrders]": fetch_PortInOrders_data,
        "Bronze.[Bandwidth].[PortOutOrders]": fetch_PortOutOrders_data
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


@then('the bandwidth table full data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame)
    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)
