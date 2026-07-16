from behave import given, when, then
from sql_connections.fabric_sql_connection import get_sql_connection, load_config
from html_report_generator import generate_html_report, save_html_report
from utils.utils import *

@given('the database connection is established for "{target_layer}" in "{environment}"')
def step_establish_connections(context, target_layer, environment):
    config = load_config()

    context.conn_target, context.cursor_target = get_sql_connection(config, target_layer, environment)

@when('I fetch gold data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_fetch_function=None, target_table=None):

    conn_target = context.conn_target
    cursor_target = context.cursor_target

    target_table_function_map = {
        "[Gold].[billing].[SOAA]": fetch_soa_gold_data,
        "[Gold].[billing].[SOAC]": fetch_soa_gold_data,
        "[Gold].[billing].[SOAI]": fetch_soa_gold_data,
        "[Gold].[billing].[ILOG]": fetch_log_gold_data,
        "[Gold].[billing].[RLOG]": fetch_log_gold_data,
        "[Gold].[billing].[ESN]": fetch_esn_iesn_gold_data,
        "[Gold].[billing].[IESN]": fetch_esn_iesn_gold_data,
        "[Gold].[billing].[CNTR]": fetch_cntr_gold_data,
        "[Gold].[billing].[IPAS]": fetch_ipas_gold_data,
        "[Gold].[billing].[NUMS]": fetch_nums_gold_data,
    }
    target_fetch_function = target_table_function_map.get(target_table)

    context.source_data_frame = read_comma_separated_txt( source_table)

    if target_fetch_function:
        try:
            context.target_data_frame = target_fetch_function(conn_target, cursor_target, target_table)
        except TypeError:
            context.target_data_frame = target_fetch_function(conn_target, cursor_target)
    else:
        raise ValueError(f"No custom fetch function found for target_table: '{target_table}'")

    context.source_table = source_table
    context.target_table = target_table


@when('I fetch gold data from "{source_table}" and "{target_table} for {disposition} disposition')
def step_compare_full_data(context, source_table, target_table, disposition):

    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_cdr_data_from_files( source_table)

    context.target_data_frame = fetch_cdr_gold_data(conn_target, cursor_target, disposition)

    context.source_table = source_table
    context.target_table = target_table

@then('the billing full data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame)

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@when('I fetch cdri gold data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_cdri_data_from_files( source_table)

    context.target_data_frame = fetch_cdri_gold_data(conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table