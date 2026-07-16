from behave import given, when, then
from utils.utils import *
from html_report_generator import *
import datetime, time


@when('I compare data between "{source_table}" and "{target_table}"')
def step_compare_alorica_reconciliation_data(context, source_table, target_table):
    from utils.utils import compare_alorica_reconciliation  # make sure this is imported

    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    context.table_name = "AloricaReconciliation"
    context.source_table = source_table
    context.target_table = target_table

    context.compare_start_time = time.time()


    context.comparison_result = compare_alorica_reconciliation(
        conn_source, cursor_source, conn_target, cursor_target
    )

    compare_duration = time.time() - context.compare_start_time
    print(f"🔍 Data compared in {compare_duration:.2f}s")

    if context.comparison_result.empty:
        print("⚠️ No data to compare. Validation aborted.")
        assert False, "No data to compare"



@then('a comparison report is generated for the AloricaReconciliation data')
def step_generate_alorica_reconciliation_report(context):
    context.report_start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    context.report_filename = f"Reports/alorica_reconciliation_validation_{timestamp}.html"


    html_report = generate_alorica_reconciliation_report(context.comparison_result)
    save_html_report(html_report)

    report_duration = time.time() - context.report_start_time
    print(f"📊 Report generated in {report_duration:.2f}s")
    print(f"   Report saved to: {context.report_filename}")

    if hasattr(context, 'compare_start_time'):
        total_duration = time.time() - context.compare_start_time
        print(f"\n✅ Validation completed in {total_duration:.2f} seconds")