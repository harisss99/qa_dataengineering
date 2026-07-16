from behave import given, when, then

from html_report_generator import generate_html_report, save_html_report
from utils.utils import *

@when('I fetch asr cdr data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_asr_cdr_source_data(conn_source, cursor_source)

    context.target_data_frame = fetch_asr_cdr_target_data(conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table

@when('I fetch datewise cdr data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_cdr_couchbase_datewise_source_data(conn_source, cursor_source)

    context.target_data_frame = fetch_cdr_couchbase_datewise_target_data(conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table
