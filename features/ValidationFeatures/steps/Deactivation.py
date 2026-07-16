from behave import when, then
from utils.utils import *
import openpyxl


@when('I process the deactivation list from "{filename}"')
def step_impl(context, filename):
    file_path = f"./{filename}"
    new_file = duplicate_excel(file_path)
    context.updated_file = new_file

    wb = openpyxl.load_workbook(new_file)

    process_customer_tab(wb, context.cursor_source)
    process_employee_tab(wb, context.cursor_source)

    wb.save(new_file)


@then('the updated file should be generated successfully')
def step_impl(context):
    assert context.updated_file is not None

    html_summary = build_email_table_from_excel(context.updated_file)
    context.html_summary = html_summary

    output_html = context.updated_file.replace(".xlsx", "_summary.html")
    with open(output_html, "w", encoding="utf-8") as f:
        f.write(html_summary)

    print(f"✅ HTML summary generated: {output_html}")
    print("Open this file in your browser, copy the table, and paste into your email.")
