from behave import given, when, then
from utils.utils import *

@when('I fetch calltype data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.source_data_frame = fetch_calltype_data_source(conn_source, cursor_source)

    context.target_data_frame = fetch_calltype_data_target(conn_target, cursor_target)

    context.source_table = source_table
    context.target_table = target_table