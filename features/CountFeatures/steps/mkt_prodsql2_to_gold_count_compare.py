from behave import given, when, then
from utils.utils import *

@when('I fetch data from "{source_table}" and "{target_table}" using custom functions')
def step_fetch_data(context, source_table, target_table):

    # Define a mapping between source_table values and their corresponding functions
    source_table_function_map = {
        "[Marketing].[dbo].[F_Order]": fetch_f_order_count_prod,
        "[Marketing].[dbo].[F_Budget]": fetch_forecast_data_prod,
        "[Marketing].[dbo].[F_Spend]": fetch_spend_data_prod,
        "[Marketing].[dbo].[F_WorkOrder]": fetch_workorder_count_prod,
    }

    target_table_function_map = {
        "[Gold].[mkt].[FactOrder]": fetch_f_order_count,
        "[Gold].[mkt].[FactForecast]": fetch_forecast_data,
        "[Gold].[mkt].[FactSpend]": fetch_spend_data,
        "[Gold].[mkt].[FactWorkOrder]": fetch_workorder_count
    }
    # Attempt to get the function based on source_table
    source_fetch_function = source_table_function_map.get(source_table)
    target_fetch_function = target_table_function_map.get(target_table)

    if source_fetch_function:
        context.source_data_frame = source_fetch_function(context.conn_source, context.cursor_source)
    else:
        raise ValueError(f"No custom fetch function found for source_table: '{source_table}'")

    if target_fetch_function:
        context.target_data_frame = target_fetch_function(context.conn_target, context.cursor_target)
    else:
        raise ValueError(f"No custom fetch function found for target_table: '{target_table}'")

@when('I fetch data by "{column_name}" from "{source_table}" and "{target_table}"')
def step_fetch_data(context, source_table, target_table, column_name):

    if column_name == "LeadDateKey":
        context.source_data_frame = fetch_data_for_lead_prod(source_table, context.conn_source, context.cursor_source)
        context.target_data_frame = fetch_data_for_lead(target_table, column_name, context.conn_target, context.cursor_target)

    elif column_name == "AssetCount":
        context.source_data_frame = fetch_asset_count_data(source_table, context.conn_source, context.cursor_source)
        context.target_data_frame = fetch_asset_count_data(target_table, context.conn_target, context.cursor_target)

    else:
        context.source_data_frame = fetch_data_by_id(source_table, column_name, context.conn_source, context.cursor_source)
        context.target_data_frame = fetch_data_by_id(target_table, column_name, context.conn_target, context.cursor_target)

def after_scenario(context, scenario):
    if hasattr(context, 'connections'):
        for conn, cursor in context.connections.values():
            if cursor:
                cursor.close()
            if conn:
                conn.close()
        context.connections = {}

