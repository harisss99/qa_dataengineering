import datetime
import inspect
import os
import re
import time
import numpy as np
import pandas as pd

from behave.runner import Context
from config import reports_path, template_html_path


# Function to generate the HTML report from the template
def generate_html_report_with_template(comparison_df, table1_name, table2_name, template_file=template_html_path):
    """Generates an HTML report for date-based comparisons."""
    with open(template_file, "r") as f:
        template = f.read()

    # Replace placeholders with actual data
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])
    comparison_df_sorted = comparison_df.sort_values(by='CreatedDate', ascending=False)
    comparison_rows = ""

    for index, row in comparison_df_sorted.iterrows():
        status_class = "status-match" if row['Match'] == "Match" else "status-mismatch"
        row_class = "row-mismatch" if row['Match'] != "Match" else ""
        comparison_rows += f"""
        <tr class="{row_class}">
            <td>{row['CreatedDate']}</td>
            <td>{row['Value in Table 1']}</td>
            <td>{row['Value in Table 2']}</td>
            <td class="{status_class}">{row['Match']}</td>
        </tr>
        """

    # Replace placeholders in the template
    report_content = template.replace("{{table1_name}}", table1_name) \
        .replace("{{table2_name}}", table2_name) \
        .replace("{{date}}", date) \
        .replace("{{comparison_rows}}", comparison_rows) \
        .replace("{{mismatch_count}}", str(mismatch_count))

    return report_content

def generate_count_report_isolated(comparison_df, table1_name, table2_name, source_date_column, target_date_column):
    """Generates an isolated HTML report for date-based comparisons with mismatch and match filter checkboxes."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])
    match_count = len(comparison_df[comparison_df['Match'] == 'Match'])

    # Generate comparison rows
    comparison_rows = ""
    for index, row in comparison_df.iterrows():
        status_class = "status-match" if row['Match'] == "Match" else "status-mismatch"
        row_class = "row-mismatch" if row['Match'] != "Match" else ""
        comparison_rows += f"""
            <tr class="{row_class}">
                <td>{row[f'{source_date_column}_Source'] if pd.notna(row[f'{source_date_column}_Source']) else 'N/A'}</td>
                <td>{row[f'{target_date_column}_Target'] if pd.notna(row[f'{target_date_column}_Target']) else 'N/A'}</td>
                <td>{row['Value in Table 1'] if pd.notna(row['Value in Table 1']) else 'N/A'}</td>
                <td>{row['Value in Table 2'] if pd.notna(row['Value in Table 2']) else 'N/A'}</td>
                <td class="{status_class}">{row['Match']}</td>
            </tr>
        """

    html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Database Table Comparison Report (Isolated)</title>
            <style>
                body {{ font-family: Arial, sans-serif; background-color: #f4f4f4; }}
                .container {{ max-width: 900px; margin: 0 auto; padding: 20px; background-color: #fff; }}
                h1 {{ color: #333; }}
                h2 {{ color: #444; }}
                .status-match {{ color: green; }}
                .status-mismatch {{ color: red; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
                table, th, td {{ border: 1px solid #ddd; }}
                th, td {{ padding: 8px; text-align: left; }}
                th {{ background-color: #f2f2f2; }}
                .row-mismatch {{ background-color: #f8d7da; }}
                .hidden {{ display: none; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Comparison Report: {table1_name} vs {table2_name}</h1>
                <p><strong>Comparison Date:</strong> {timestamp}</p>
                <p><strong>Matched Records:</strong> {match_count}</p>
                <p><strong>Mismatched Records:</strong> {mismatch_count}</p>

                <!-- Checkboxes for filtering -->
                <label>
                    <input type="checkbox" id="ignoreMatched" onchange="toggleIgnoredRecords('match')">
                    Ignore Matched Records
                </label>
                <label>
                    <input type="checkbox" id="ignoreMismatched" onchange="toggleIgnoredRecords('mismatch')">
                    Ignore Mismatched Records
                </label>

                <h2>Comparison Results:</h2>
                <table>
                    <thead>
                        <tr>
                            <th>{source_date_column} (Source)</th>
                            <th>{target_date_column} (Target)</th>
                            <th>Count in {table1_name}</th>
                            <th>Count in {table2_name}</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {comparison_rows}
                    </tbody>
                </table>
            </div>

            <script>
                // Function to toggle ignored records based on type ('match' or 'mismatch')
                function toggleIgnoredRecords(type) {{
                    const ignoreMatchedCheckbox = document.getElementById('ignoreMatched');
                    const ignoreMismatchedCheckbox = document.getElementById('ignoreMismatched');
                    const rows = document.querySelectorAll('tbody tr');

                    rows.forEach(row => {{
                        const statusCell = row.querySelector('td:last-child');
                        const isMatch = statusCell.textContent.trim() === 'Match';
                        const isMismatch = !isMatch && statusCell.textContent.includes('Mismatch');

                        // Reset visibility
                        row.classList.remove('hidden');

                        // Apply individual filters
                        if (type === 'match' && ignoreMatchedCheckbox.checked && isMatch) {{
                            row.classList.add('hidden');
                        }}
                        if (type === 'mismatch' && ignoreMismatchedCheckbox.checked && isMismatch) {{
                            row.classList.add('hidden');
                        }}

                        // Apply combined effect
                        if (ignoreMatchedCheckbox.checked && isMatch) {{
                            row.classList.add('hidden');
                        }}
                        if (ignoreMismatchedCheckbox.checked && isMismatch) {{
                            row.classList.add('hidden');
                        }}
                    }});
                }}

                // Apply filters on load
                window.onload = function() {{
                    toggleIgnoredRecords('match');
                    toggleIgnoredRecords('mismatch');
                }}
            </script>
        </body>
        </html>
    """
    return html_content

# Function to save the HTML report
def save_html_report(html_or_tuple):
    """
    Save generic comparison HTML + CSV report.
    Works with either:
    - html_or_tuple = HTML string
    - html_or_tuple = tuple (html_content, csv_path)
    """
    import os, datetime, inspect

    # Extract context if available
    context = None
    frame = inspect.currentframe()
    while frame:
        maybe_context = frame.f_locals.get('context')
        if maybe_context:
            context = maybe_context
            break
        frame = frame.f_back

    # Determine HTML content and CSV path
    if isinstance(html_or_tuple, tuple):
        html_content, csv_generated_path = html_or_tuple
    else:
        html_content = html_or_tuple
        csv_generated_path = None

    # Determine subfolder name
    target_table = getattr(context, 'target_table', 'unknown_target') if context else 'unknown_target'

    def clean(value):
        return re.sub(r'_+', '_', re.sub(r'[^\w]', '_', str(value))).strip('_') if value else ''

    safe_target = clean(target_table)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    subfolder_name = f"{timestamp}_{safe_target}"
    subfolder_path = os.path.join(reports_path, subfolder_name)
    os.makedirs(subfolder_path, exist_ok=True)

    html_path = os.path.join(subfolder_path, "comparison_report.html")
    csv_path = os.path.join(subfolder_path, "comparison.csv")

    # Move CSV if it exists
    if csv_generated_path and os.path.exists(csv_generated_path):
        os.replace(csv_generated_path, csv_path)
        print(f"✅ CSV saved to: {csv_path}")

    # Save HTML
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"✅ HTML report saved to: {html_path}")


def generate_html_report_for_review_status(comparison_df, table1_name, table2_name, table3_name=None,
                                           template_file=template_html_path):
    """Generates an HTML report for ReviewStatus comparison across Bronze, Silver, and optionally Gold."""

    # Create a custom template directly in the function instead of using external template
    template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ReviewStatus Comparison Report</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
        .container { max-width: 900px; margin: 0 auto; padding: 20px; background-color: #fff; }
        h1 { color: #333; }
        h2 { color: #444; }
        .status-match { color: green; }
        .status-mismatch { color: red; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        table, th, td { border: 1px solid #ddd; }
        th, td { padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        .row-mismatch {
            background-color: #f8d7da;
        }

        /* Add a hidden class to hide matched rows */
        .hidden {
            display: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>ReviewStatus Comparison Report</h1>
        <p><strong>Tables:</strong> {{table1_name}} vs {{table2_name}}{{table3_name_display}}</p>
        <p><strong>Comparison Date:</strong> {{date}}</p>
        <p><strong>Mismatches found:</strong> {{mismatch_count}}</p>

        <!-- Add checkbox to ignore matched records -->
        <label>
            <input type="checkbox" id="ignoreMatched" onchange="toggleIgnoredRecords()">
            Ignore Matched Records
        </label>

        <h2>Comparison Results:</h2>
        <table>
            <thead>
                <tr>
                    <th>ReviewStatus</th>
                    <th>In Bronze</th>
                    <th>In Silver</th>
                    {{gold_header}}
                    <th>Match Status</th>
                </tr>
            </thead>
            <tbody>
                {{comparison_rows}}
            </tbody>
        </table>
    </div>

    <script>
        // Function to toggle ignored matched records
        function toggleIgnoredRecords() {
            const ignoreCheckbox = document.getElementById('ignoreMatched');
            const rows = document.querySelectorAll('tr:not(.row-mismatch)');

            rows.forEach(row => {
                if (ignoreCheckbox.checked && !row.classList.contains('header')) {
                    row.classList.add('hidden');
                } else {
                    row.classList.remove('hidden');
                }
            });
        }

        // Ensure the checkbox works as soon as the page is loaded
        window.onload = function() {
            const ignoreCheckbox = document.getElementById('ignoreMatched');
            if (ignoreCheckbox.checked) {
                toggleIgnoredRecords();
            }
        }
    </script>
</body>
</html>
"""

    # Get the current timestamp
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Count mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate table rows dynamically
    comparison_rows = ""
    for index, row in comparison_df.iterrows():
        status_class = "status-match" if row['Match'] == "Match" else "status-mismatch"
        row_class = "row-mismatch" if row['Match'] != "Match" else ""

        comparison_rows += f"""
        <tr class="{row_class}">
            <td>{row['ReviewStatus']}</td>
            <td>{'✅' if row['In Bronze'] else '❌'}</td>
            <td>{'✅' if row['In Silver'] else '❌'}</td>"""

        if table3_name:
            comparison_rows += f"<td>{'✅' if row['In Gold'] else '❌'}</td>"

        comparison_rows += f"<td class='{status_class}'>{row['Match']}</td></tr>"

    # Prepare the Gold header and table3_name display
    gold_header = "<th>In Gold</th>" if table3_name else ""
    table3_name_display = f" vs {table3_name}" if table3_name else ""

    # Replace placeholders in the template
    report_content = template.replace("{{table1_name}}", table1_name) \
        .replace("{{table2_name}}", table2_name) \
        .replace("{{table3_name_display}}", table3_name_display) \
        .replace("{{gold_header}}", gold_header) \
        .replace("{{date}}", date) \
        .replace("{{comparison_rows}}", comparison_rows) \
        .replace("{{mismatch_count}}", str(mismatch_count))

    return report_content


def generate_html_report_for_rolka_response(comparison_df):
    """Generates an HTML report for RolkaResponse table validation."""

    # ✅ Define the template directly in the function
    template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RolkaResponse Table Comparison</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
        .container { max-width: 1000px; margin: 0 auto; padding: 20px; background-color: #fff; }
        h1 { color: #333; }
        .status-match { color: green; }
        .status-mismatch { color: red; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        table, th, td { border: 1px solid #ddd; }
        th, td { padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        .row-mismatch { background-color: #f8d7da; }
    </style>
</head>
<body>
    <div class="container">
        <h1>RolkaResponse Table Comparison</h1>
        <p><strong>Comparison Date:</strong> {{date}}</p>
        <p><strong>Mismatches found:</strong> {{mismatch_count}}</p>
        <h2>Comparison Results:</h2>
        <table>
            <thead>
                <tr>
                    <th>RolkaResponseId</th>
                    <th>Exists in Bronze</th>
                    <th>Exists in Silver</th>
                    <th>Exists in Gold</th>
                    <th>Rejection Note</th>
                    <th>Description</th>
                    <th>Category</th>
                    <th>Match Status</th>
                </tr>
            </thead>
            <tbody>
                {{comparison_rows}}
            </tbody>
        </table>
    </div>
</body>
</html>"""

    # ✅ Define the report title
    report_title = "RolkaResponse Table Comparison"

    # ✅ Get the current timestamp
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ✅ Count mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # ✅ Generate table rows dynamically
    comparison_rows = ""
    for _, row in comparison_df.iterrows():
        row_class = "row-mismatch" if row['Match'] != "Match" else "row-match"

        comparison_rows += f"""
        <tr class="{row_class}">
            <td>{row['RolkaResponseId']}</td>
            <td>{'✅' if pd.notna(row.get('DocumentType_Bronze')) else '❌'}</td>
            <td>{'✅' if pd.notna(row.get('DocumentType_Silver')) else '❌'}</td>
            <td>{'✅' if pd.notna(row.get('DocumentType_Gold')) else '❌'}</td>
            <td>{row.get('RejectionNote_Bronze', '')}</td>
            <td>{row.get('Description_Bronze', '')}</td>
            <td>{row.get('Category_Bronze', '')}</td>
            <td class="{'status-match' if row['Match'] == 'Match' else 'status-mismatch'}">{row['Match']}</td>
        </tr>
        """

    # ✅ Replace placeholders in the template
    report_content = template.replace("{{title}}", report_title) \
        .replace("{{date}}", date) \
        .replace("{{mismatch_count}}", str(mismatch_count)) \
        .replace("{{comparison_rows}}", comparison_rows)

    return report_content


def generate_html_report_for_idv_status(comparison_df):
    """Generates an HTML report for IDVStatus table comparison."""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])
    total_records = len(comparison_df)
    total_matches = len(comparison_df[comparison_df['Match'] == 'Match'])

    # Get unique IDVStatus values from mismatched records
    mismatched_statuses = comparison_df[comparison_df['Match'] != 'Match']['IDVStatusId'].unique()

    html_content = f"""
    <html>
    <head>
        <title>IDVStatus Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>IDVStatus Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {total_records}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{mismatch_count}</span></p>
        <hr>
    """

    # All Mismatched Records
    mismatch_df = comparison_df[comparison_df['Match'] != 'Match']
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched IDVStatus Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            mismatch_rows.append(f"""
                <tr>
                    <td>{row['IDVStatusId']}</td>
                    <td>{'✅' if pd.notna(row.get('IDVStatus_Bronze')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('IDVStatus_Silver')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('IDVStatus')) else '❌'}</td>
                    <td>{row.get('IDVStatus_Bronze', '')}</td>
                    <td>{row.get('IDVStatus_Silver', '')}</td>
                    <td>{row.get('IDVStatus', '')}</td>
                    <td class='mismatch'>{row['Match']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>IDVStatusId</th>
                    <th>Exists in Bronze</th>
                    <th>Exists in Silver</th>
                    <th>Exists in Gold</th>
                    <th>Bronze IDVStatus</th>
                    <th>Silver IDVStatus</th>
                    <th>Gold IDVStatus</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # All Matching Records
    match_df = comparison_df[comparison_df['Match'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>Matching IDVStatus Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            match_rows.append(f"""
                <tr>
                    <td>{row['IDVStatusId']}</td>
                    <td>{'✅' if pd.notna(row.get('IDVStatus_Bronze')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('IDVStatus_Silver')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('IDVStatus')) else '❌'}</td>
                    <td>{row.get('IDVStatus_Bronze', '')}</td>
                    <td>{row.get('IDVStatus_Silver', '')}</td>
                    <td>{row.get('IDVStatus', '')}</td>
                    <td class='match'>{row['Match']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>IDVStatusId</th>
                    <th>Exists in Bronze</th>
                    <th>Exists in Silver</th>
                    <th>Exists in Gold</th>
                    <th>Bronze IDVStatus</th>
                    <th>Silver IDVStatus</th>
                    <th>Gold IDVStatus</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_html_report_for_rolka_event(comparison_df):
    """Generates an HTML report for RolkaEvent table comparison."""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])
    total_records = len(comparison_df)
    total_matches = len(comparison_df[comparison_df['Match'] == 'Match'])

    # Get unique event values from mismatched records
    mismatched_events = comparison_df[comparison_df['Match'] != 'Match']['EventId'].unique()

    html_content = f"""
    <html>
    <head>
        <title>RolkaEvent Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>RolkaEvent Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {total_records}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{mismatch_count}</span></p>
        <hr>
    """

    # All Mismatched Records
    mismatch_df = comparison_df[comparison_df['Match'] != 'Match']
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched Event Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            mismatch_rows.append(f"""
                <tr>
                    <td>{row['EventId']}</td>
                    <td>{'✅' if pd.notna(row.get('Event_Bronze')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('Event_Silver')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('Event')) else '❌'}</td>
                    <td>{row.get('Event_Bronze', '')}</td>
                    <td>{row.get('Event_Silver', '')}</td>
                    <td>{row.get('Event', '')}</td>
                    <td class='mismatch'>{row['Match']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>EventId</th>
                    <th>Exists in Bronze</th>
                    <th>Exists in Silver</th>
                    <th>Exists in Gold</th>
                    <th>Bronze Event</th>
                    <th>Silver Event</th>
                    <th>Gold Event</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # All Matching Records
    match_df = comparison_df[comparison_df['Match'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>Matching Event Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            match_rows.append(f"""
                <tr>
                    <td>{row['EventId']}</td>
                    <td>{'✅' if pd.notna(row.get('Event_Bronze')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('Event_Silver')) else '❌'}</td>
                    <td>{'✅' if pd.notna(row.get('Event')) else '❌'}</td>
                    <td>{row.get('Event_Bronze', '')}</td>
                    <td>{row.get('Event_Silver', '')}</td>
                    <td>{row.get('Event', '')}</td>
                    <td class='match'>{row['Match']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>EventId</th>
                    <th>Exists in Bronze</th>
                    <th>Exists in Silver</th>
                    <th>Exists in Gold</th>
                    <th>Bronze Event</th>
                    <th>Silver Event</th>
                    <th>Gold Event</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_html_report_for_rolka_TRSURDDocument(comparison_df):
    """
    Generates an HTML report for rolka_TRSURDDocument table comparison.
    Args:
        comparison_df (pd.DataFrame): DataFrame containing the comparison results.
    Returns:
        str: HTML content for the report.
    """
    template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>rolka_TRSURDDocument Table Comparison</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
            .container { max-width: 1000px; margin: 0 auto; padding: 20px; background-color: #fff; }
            h1 { color: #333; }
            .status-match { color: green; }
            .status-mismatch { color: red; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; }
            table, th, td { border: 1px solid #ddd; }
            th, td { padding: 8px; text-align: left; }
            th { background-color: #f2f2f2; }
            .row-mismatch { background-color: #f8d7da; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>rolka_TRSURDDocument Table Comparison</h1>
            <p><strong>Comparison Date:</strong> {{date}}</p>
            <p><strong>Mismatches found:</strong> {{mismatch_count}}</p>
            <h2>Comparison Results:</h2>
            <table>
                <thead>
                    <tr>
                        <th>DocumentId</th>
                        <th>Exists in Bronze</th>
                        <th>Exists in Silver</th>
                        <th>DocumentName</th>
                        <th>Match Status</th>
                    </tr>
                </thead>
                <tbody>
                    {{comparison_rows}}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    comparison_rows = ""
    for _, row in comparison_df.iterrows():
        row_class = "row-mismatch" if row['Match'] != "Match" else "row-match"

        comparison_rows += f"""
        <tr class="{row_class}">
            <td>{row['TRSURDDocumentId']}</td>
            <td>{'✅' if pd.notna(row.get('DocumentName_Bronze')) else '❌'}</td>
            <td>{'✅' if pd.notna(row.get('DocumentName_Silver')) else '❌'}</td>
            <td>{row.get('DocumentName_Bronze', '')}</td>
            <td class="{'status-match' if row['Match'] == 'Match' else 'status-mismatch'}">{row['Match']}</td>
        </tr>
        """

    report_content = template.replace("{{date}}", date) \
        .replace("{{mismatch_count}}", str(mismatch_count)) \
        .replace("{{comparison_rows}}", comparison_rows)

    return report_content


def generate_html_report_for_process_status(comparison_df):
    """Generates an HTML report for ProcessStatus comparison."""
    # Define the HTML template directly within the function
    template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ProcessStatus Table Comparison</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
            .container { max-width: 1000px; margin: 0 auto; padding: 20px; background-color: #fff; }
            h1 { color: #333; }
            .status-match { color: green; }
            .status-mismatch { color: red; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; }
            table, th, td { border: 1px solid #ddd; }
            th, td { padding: 8px; text-align: left; }
            th { background-color: #f2f2f2; }
            .row-mismatch { background-color: #f8d7da; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>ProcessStatus Table Comparison</h1>
            <p><strong>Comparison Date:</strong> {{date}}</p>
            <p><strong>Mismatches found:</strong> {{mismatch_count}}</p>
            <h2>Comparison Results:</h2>
            <table>
                <thead>
                    <tr>
                        <th>TRSURDProcessStatusId</th>
                        <th>Exists in Bronze</th>
                        <th>Exists in Silver</th>
                        <th>ProcessStatus</th>
                        <th>Match Status</th>
                    </tr>
                </thead>
                <tbody>
                    {{comparison_rows}}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """

    # Get the current timestamp
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Count mismatches
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    # Generate table rows dynamically
    comparison_rows = ""
    for _, row in comparison_df.iterrows():
        row_class = "row-mismatch" if row['Match'] != 'Match' else "row-match"

        comparison_rows += f"""
        <tr class="{row_class}">
            <td>{row['TRSURDProcessStatusId']}</td>
            <td>{'✅' if pd.notna(row.get('ProcessStatus_Bronze')) else '❌'}</td>
            <td>{'✅' if pd.notna(row.get('ProcessStatus_Silver')) else '❌'}</td>
            <td>{row.get('ProcessStatus_Bronze', '')}</td>
            <td class="{'status-match' if row['Match'] == 'Match' else 'status-mismatch'}">{row['Match']}</td>
        </tr>
        """

    # Replace placeholders in the template
    report_content = template.replace("{{date}}", date) \
        .replace("{{mismatch_count}}", str(mismatch_count)) \
        .replace("{{comparison_rows}}", comparison_rows)

    return report_content


def generate_html_report_for_customer(comparison_df):
    """Generates an HTML report for Customer comparison."""
    template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Customer Table Comparison</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; }
            .container { max-width: 1000px; margin: 0 auto; padding: 20px; background-color: #fff; }
            h1 { color: #333; }
            .status-match { color: green; }
            .status-mismatch { color: red; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; }
            table, th, td { border: 1px solid #ddd; }
            th, td { padding: 8px; text-align: left; }
            th { background-color: #f2f2f2; }
            .row-mismatch { background-color: #f8d7da; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Customer Table Comparison</h1>
            <p><strong>Comparison Date:</strong> {{date}}</p>
            <p><strong>Mismatches found:</strong> {{mismatch_count}}</p>
            <h2>Comparison Results:</h2>
            <table>
                <thead>
                    <tr>
                        <th>TRSURDCustomerId</th>
                        <th>Mismatched Columns</th>
                        <th>Match Status</th>
                    </tr>
                </thead>
                <tbody>
                    {{comparison_rows}}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mismatch_count = len(comparison_df[comparison_df['Match'] != 'Match'])

    comparison_rows = ""
    for _, row in comparison_df.iterrows():
        row_class = "row-mismatch" if row['Match'] != 'Match' else "row-match"
        mismatch_details = ', '.join(row['Mismatched_Columns']) if row['Match'] == "Mismatch" else "N/A"
        comparison_rows += f"""
        <tr class="{row_class}">
            <td>{row['TRSURDCustomerId']}</td>
            <td>{mismatch_details}</td>
            <td class="{'status-match' if row['Match'] == 'Match' else 'status-mismatch'}">{row['Match']}</td>
        </tr>
        """

    report_content = template.replace("{{date}}", date) \
        .replace("{{mismatch_count}}", str(mismatch_count)) \
        .replace("{{comparison_rows}}", comparison_rows)

    return report_content

def generate_html_report(result_df, context=None, max_display_mismatches=500):
    """
    Generate HTML validation report.
    - Shows full table if rows <= 500
    - Otherwise shows preview of mismatches (up to max_display_mismatches) with correct preview note
    - Always writes all mismatched rows (including missing rows) to CSV
    """

    # Try to get context automatically if not provided
    if context is None:
        frame = inspect.currentframe()
        while frame:
            maybe_context = frame.f_locals.get('context')
            if maybe_context is not None:
                context = maybe_context
                break
            frame = frame.f_back

    source_table = getattr(context, 'source_table', 'unknown_source') if context else 'unknown_source'
    target_table = getattr(context, 'target_table', 'unknown_target') if context else 'unknown_target'

    total_source_records = result_df.attrs.get("total_source_records", "N/A")
    total_target_records = result_df.attrs.get("total_target_records", "N/A")
    total_count = len(result_df)

    match_count = (result_df['Match_Status'] == 'Match').sum()
    # Use mismatches DataFrame to get consistent count
    mismatches = result_df[result_df['Match_Status'].isin(
        ['Mismatch', 'Missing in Source', 'Missing in Target']
    )]
    mismatch_count = len(mismatches)

    # Row count difference message
    if isinstance(total_source_records, int) and isinstance(total_target_records, int):
        if total_source_records > total_target_records:
            row_count_diff_msg = f"<span style='color:brown'>Source has {total_source_records - total_target_records} more rows</span>"
        elif total_target_records > total_source_records:
            row_count_diff_msg = f"<span style='color:brown'>Target has {total_target_records - total_source_records} more rows</span>"
        else:
            row_count_diff_msg = "Source and Target have the same number of rows"
    else:
        row_count_diff_msg = "Row counts unavailable"

    # CSV export for mismatches (all mismatches)
    csv_path = None
    if not mismatches.empty:
        csv_filename = "comparison.csv"
        if context and hasattr(context, 'reports_path'):
            csv_path = os.path.join(context.reports_path, csv_filename)
        else:
            csv_path = csv_filename
        mismatches.to_csv(csv_path, index=False, encoding="utf-8")

    # Decide what to show in HTML and the preview note
    preview_note = ""
    if total_count <= 500:
        display_df = result_df.copy()
    else:
        # dataset is large — show mismatches preview (or none if there are no mismatches)
        if mismatch_count == 0:
            display_df = pd.DataFrame()  # empty preview
            preview_note = "<p><i>No mismatches found.</i></p>"
        elif mismatch_count > max_display_mismatches:
            display_df = mismatches.head(max_display_mismatches).copy()
            preview_note = (
                f"<p><i>Mismatches Table</i></p>"
            )
        else:
            # mismatches exist but are fewer than preview limit -> show all mismatches
            display_df = mismatches.copy()
            preview_note = (
                f"<p><i>Mismatches Table</i></p>"
            )

    # Convert display DataFrame to HTML
    def highlight_mismatches(row):
        styles = [""] * len(row)
        if row["Match_Status"] == "Mismatch":
            mismatched = row["Mismatched_Columns"]
            if isinstance(mismatched, list):
                for col in mismatched:
                    source_col = f"{col}_source"
                    target_col = f"{col}_target"
                    if source_col in row.index:
                        styles[row.index.get_loc(source_col)] = "background-color: #ffcccc"  # light red
                    if target_col in row.index:
                        styles[row.index.get_loc(target_col)] = "background-color: #ffcccc"
        return styles

    if not display_df.empty:
        styler = display_df.style.apply(highlight_mismatches, axis=1)
        html_table = styler.to_html(index=False, escape=False)
    else:
        html_table = "<p><i>No rows to display</i></p>"

    # Final HTML content
    html_content = f"""
    <html>
    <head>
        <title>Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; }}
            table {{ border-collapse: collapse; width: 100%; font-size: 12px; }}
            th, td {{ border: 1px solid black; padding: 4px; text-align: left; }}
            th {{ background-color: #f2f2f2; font-size: 12px; }}
            caption {{ text-align: left; font-style: italic; margin-bottom: 6px; }}
        </style>
    </head>
    <body>
        <h2>Validation Report for {source_table} vs {target_table}</h2>
        <p><b>Total Records in Source:</b> {total_source_records}</p>
        <p><b>Total Records in Target:</b> {total_target_records}</p>
        <p><b>Row Count Difference:</b> {row_count_diff_msg}</p>
        <p><b>Total Records Compared:</b> {total_count}</p>
        <p><b>Matched Rows:</b> {match_count}</p>
        <p><b>Mismatched / Missing Rows:</b> {mismatch_count}</p>
        {preview_note}
        {html_table}
    </body>
    </html>
    """

    return html_content, csv_path

def generate_factusage_html_report(result_dict, total_matches, total_mismatches, mismatched_contact_keys):
    """
    Generate an HTML report organized by source-to-target comparisons.
    Each section shows the source and target values, along with match/mismatch status.
    Also includes a summary of total matching and mismatching records at the top.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Generate the HTML header
    html_content = f"""
    <html>
    <head>
        <title>FactUsage Data Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2, h3 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 30px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; position: sticky; top: 0; z-index: 2; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}  /* Green for matches */
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}  /* Red for mismatches */
        </style>
    </head>
    <body>
        <h1>FactUsage Data Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ContactKeys:</b> {", ".join(str(key) for key in mismatched_contact_keys)}</p>
        <hr>
    """

    # Add detailed comparison for each ContactKey
    for contact_key, df in result_dict.items():
        if df.empty:
            continue  # Skip empty dataframes

        # Add a section for each ContactKey
        html_content += f"""
        <h2>ContactKey: {contact_key}</h2>
        <p><b>Matches:</b> {df[["ProductKey_Match", "DateKey_Match", "LifetimeBillableMins_Match", "TotalLifetimeBillableMins_Match"]].all(axis=1).sum()}</p>
        <p><b>Mismatches:</b> {len(df) - df[["ProductKey_Match", "DateKey_Match", "LifetimeBillableMins_Match", "TotalLifetimeBillableMins_Match"]].all(axis=1).sum()}</p>
        """

        # Determine which date column to use
        date_source_value = None
        if "DateKey_Source" in df.columns:
            date_source_value = df["DateKey_Source"].iloc[0]
        elif "DateID" in df.columns:
            date_source_value = df["DateID"].iloc[0]
        elif "SourceDateKey" in df.columns:
            date_source_value = df["SourceDateKey"].iloc[0]
        else:
            date_source_value = "N/A"

        # Create a detailed table for source and target values
        detailed_data = {
            "Field": ["ProductKey", "DateKey", "LifetimeBillableMins", "TotalLifetimeBillableMins"],
            "Source Value": [
                df["ProductKey_Source"].iloc[0],
                date_source_value,
                df["LifetimeBillableMins_Source"].iloc[0],
                df["TotalLifetimeBillableMins_Source"].iloc[0],
            ],
            "Target Value": [
                df["ProductKey_Target"].iloc[0],
                df["DateKey_Target"].iloc[0],
                df["LifetimeBillableMins_Target"].iloc[0],
                df["TotalLifetimeBillableMins_Target"].iloc[0],
            ],
            "Match Status": [
                "&#x2705; Match" if df["ProductKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["DateKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["LifetimeBillableMins_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["TotalLifetimeBillableMins_Match"].all() else "&#x274C; Mismatch",
            ]
        }
        detailed_df = pd.DataFrame(detailed_data)

        # Apply CSS classes to the Match Status column
        detailed_df["Match Status"] = detailed_df["Match Status"].apply(
            lambda x: f"<span class='match'>{x}</span>" if "&#x2705;" in x else f"<span class='mismatch'>{x}</span>"
        )

        # Convert detailed DataFrame to HTML table
        html_table = detailed_df.to_html(index=False, escape=False)
        html_content += html_table

    html_content += "</body></html>"
    return html_content


def generate_factregistration_html_report(result_dict, total_matches, total_mismatches, mismatched_contact_keys):
    """
    Generate an HTML report organized by source-to-target comparisons.
    Each section shows the source and target values, along with match/mismatch status.
    Also includes a summary of total matching and mismatching records at the top.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Generate the HTML header
    html_content = f"""
    <html>
    <head>
        <title>FactRegistration Data Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2, h3 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 30px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; position: sticky; top: 0; z-index: 2; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}  /* Green for matches */
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}  /* Red for mismatches */
        </style>
    </head>
    <body>
        <h1>FactRegistration Data Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ContactKeys:</b> {", ".join(str(key) for key in mismatched_contact_keys)}</p>
        <hr>
    """

    # Add detailed comparison for each ContactKey
    for contact_key, df in result_dict.items():
        if df.empty:
            continue  # Skip empty dataframes

        # Add a section for each ContactKey
        html_content += f"""
        <h2>ContactKey: {contact_key}</h2>
        <p><b>Matches:</b> {df[["AssetKey_Match", "DateKey_Match", "EventKey_Match", "RolkaReviewStatusKey_Match",
                                "RolkaIDVStatusKey_Match", "AgentKey_Match", "RolkaResponseKey_Match"]].all(axis=1).sum()}</p>
        <p><b>Mismatches:</b> {len(df) - df[["AssetKey_Match", "DateKey_Match", "EventKey_Match", "RolkaReviewStatusKey_Match",
                                             "RolkaIDVStatusKey_Match", "AgentKey_Match", "RolkaResponseKey_Match"]].all(axis=1).sum()}</p>
        """

        # Create a detailed table for source and target values
        detailed_data = {
            "Field": ["AssetKey", "DateKey", "EventKey", "RolkaReviewStatusKey", "RolkaIDVStatusKey", "AgentKey",
                      "RolkaResponseKey"],
            "Source Value": [
                df["AssetKey_Source"].iloc[0],
                df["DateKey_Source"].iloc[0],
                df["EventKey_Source"].iloc[0],
                df["RolkaReviewStatusKey_Source"].iloc[0],
                df["RolkaIDVStatusKey_Source"].iloc[0],
                df["AgentKey_Source"].iloc[0],
                df["RolkaResponseKey_Source"].iloc[0],
            ],
            "Target Value": [
                df["AssetKey_Target"].iloc[0],
                df["DateKey_Target"].iloc[0],
                df["EventKey_Target"].iloc[0],
                df["RolkaReviewStatusKey_Target"].iloc[0],
                df["RolkaIDVStatusKey_Target"].iloc[0],
                df["AgentKey_Target"].iloc[0],
                df["RolkaResponseKey_Target"].iloc[0],
            ],
            "Match Status": [
                "&#x2705; Match" if df["AssetKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["DateKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["EventKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["RolkaReviewStatusKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["RolkaIDVStatusKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["AgentKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["RolkaResponseKey_Match"].all() else "&#x274C; Mismatch",
            ]
        }
        detailed_df = pd.DataFrame(detailed_data)

        # Apply CSS classes to the Match Status column
        detailed_df["Match Status"] = detailed_df["Match Status"].apply(
            lambda x: f"<span class='match'>{x}</span>" if "&#x2705;" in x else f"<span class='mismatch'>{x}</span>"
        )

        # Convert detailed DataFrame to HTML table
        html_table = detailed_df.to_html(index=False, escape=False)
        html_content += html_table

    html_content += "</body></html>"
    return html_content


def generate_factdocument_html_report(result_dict, total_matches, total_mismatches, mismatched_contact_keys):
    """
    Generate an HTML report organized by source-to-target comparisons.
    Each section shows the source and target values, along with match/mismatch status.
    Also includes a summary of total matching and mismatching records at the top.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Generate the HTML header
    html_content = f"""
    <html>
    <head>
        <title>FactDocument Data Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2, h3 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 30px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; position: sticky; top: 0; z-index: 2; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}  /* Green for matches */
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}  /* Red for mismatches */
        </style>
    </head>
    <body>
        <h1>FactDocument Data Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ContactKeys:</b> {", ".join(str(key) for key in mismatched_contact_keys)}</p>
        <hr>
    """

    # Add detailed comparison for each ContactKey
    for contact_key, df in result_dict.items():
        if df.empty:
            continue  # Skip empty dataframes

        # Add a section for each ContactKey
        html_content += f"""
        <h2>ContactKey: {contact_key}</h2>
        <p><b>Matches:</b> {df[["AgentKey_Match", "DateKey_Match", "DocumentTypeKey_Match", "StatusKey_Match"]].all(axis=1).sum()}</p>
        <p><b>Mismatches:</b> {len(df) - df[["AgentKey_Match", "DateKey_Match", "DocumentTypeKey_Match", "StatusKey_Match"]].all(axis=1).sum()}</p>
        """

        # Create a detailed table for source and target values
        detailed_data = {
            "Field": ["AgentKey", "DateKey", "DocumentTypeKey", "StatusKey"],
            "Source Value": [
                df["AgentKey_Source"].iloc[0],
                df["DateKey_Source"].iloc[0],
                df["DocumentTypeKey_Source"].iloc[0],
                df["StatusKey_Source"].iloc[0],
            ],
            "Target Value": [
                df["AgentKey_Target"].iloc[0],
                df["DateKey_Target"].iloc[0],
                df["DocumentTypeKey_Target"].iloc[0],
                df["StatusKey_Target"].iloc[0],
            ],
            "Match Status": [
                "&#x2705; Match" if df["AgentKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["DateKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["DocumentTypeKey_Match"].all() else "&#x274C; Mismatch",
                "&#x2705; Match" if df["StatusKey_Match"].all() else "&#x274C; Mismatch",
            ]
        }
        detailed_df = pd.DataFrame(detailed_data)

        # Apply CSS classes to the Match Status column
        detailed_df["Match Status"] = detailed_df["Match Status"].apply(
            lambda x: f"<span class='match'>{x}</span>" if "&#x2705;" in x else f"<span class='mismatch'>{x}</span>"
        )

        # Convert detailed DataFrame to HTML table
        html_table = detailed_df.to_html(index=False, escape=False)
        html_content += html_table

    html_content += "</body></html>"
    return html_content


def generate_sfdata_html_report(results):
    """
    Generate an enhanced HTML report with clear LeadID sections
    Each section shows Field, Source Value, Target Value, and Match Status
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # CSS styling for the report
    css_style = """
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 20px;
            line-height: 1.6;
        }
        h1, h2, h3 {
            color: #2c3e50;
        }
        .summary {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            border: 1px solid #ddd;
        }
        .lead-section {
            margin-bottom: 30px;
            border: 1px solid #ddd;
            border-radius: 5px;
            padding: 15px;
            page-break-inside: avoid;
        }
        .lead-header {
            background-color: #3498db;
            color: white;
            padding: 10px;
            margin: -15px -15px 15px -15px;
            border-radius: 5px 5px 0 0;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }
        th {
            background-color: #f2f2f2;
        }
        .match {
            background-color: #d4edda;
            color: #155724;
        }
        .mismatch {
            background-color: #f8d7da;
            color: #721c24;
        }
        .match-icon {
            color: green;
            font-weight: bold;
        }
        .mismatch-icon {
            color: red;
            font-weight: bold;
        }
        .section-title {
            margin-top: 30px;
            margin-bottom: 10px;
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 5px;
        }
    </style>
    """

    # Summary section
    summary_html = f"""
    <div class="summary">
        <h2>Validation Summary</h2>
        <p><strong>Generated On:</strong> {timestamp}</p>
        <p><strong>Total Records Compared:</strong> {results['comparison_data'].shape[0]}</p>
        <p><strong>Perfect Matches:</strong> <span class="match">{results['perfect_matches']}</span></p>
        <p><strong>Records with Mismatches:</strong> <span class="mismatch">{results['any_mismatch']}</span></p>
        <p><strong>Mismatched LeadIDs:</strong> {', '.join(results['mismatch_ids']) if results['mismatch_ids'] else 'None'}</p>
    </div>
    """

    # Field statistics section
    field_stats_rows = ""
    for field, stats in results['field_stats'].items():
        field_stats_rows += f"""
        <tr>
            <td>{field}</td>
            <td>{stats['match_count']}</td>
            <td>{stats['match_percentage']}%</td>
        </tr>
        """

    field_stats_html = f"""
    <div class="section-title">Field-Level Match Statistics</div>
    <table>
        <tr>
            <th>Field</th>
            <th>Match Count</th>
            <th>Match Percentage</th>
        </tr>
        {field_stats_rows}
    </table>
    """

    # LeadID sections
    lead_sections_html = ""
    comparison_fields = [
        'LeadChannel', 'LeadSubChannel', 'LeadType', 'LeadSocialMedia',
        'LeadDate', 'LeadStatus', 'LeadDisposition', 'LeadCampaign',
        'LeadOrigin', 'ContactID', 'OrderID', 'WorkOrderID',
        'SF_ProductName', 'UTMCampaign'
    ]

    # Group by LeadID
    grouped = results['comparison_data'].groupby('LeadID')

    for lead_id, group in grouped:
        # Create comparison table for this LeadID
        comparison_rows = ""

        for field in comparison_fields:
            source_col = f"{field}_Source"
            target_col = f"{field}_Target"
            match_col = f"{field}_Match"

            source_value = group[source_col].iloc[0]
            target_value = group[target_col].iloc[0]
            is_match = group[match_col].iloc[0]

            match_status = "✓ MATCH" if is_match else "✗ MISMATCH"
            status_class = "match-icon" if is_match else "mismatch-icon"

            comparison_rows += f"""
            <tr>
                <td>{field}</td>
                <td>{source_value}</td>
                <td>{target_value}</td>
                <td class="{status_class}">{match_status}</td>
            </tr>
            """

        lead_sections_html += f"""
        <div class="lead-section">
            <div class="lead-header">
                <h3>LeadID: {lead_id}</h3>
            </div>
            <table>
                <tr>
                    <th>Field</th>
                    <th>Source Value</th>
                    <th>Target Value</th>
                    <th>Match Status</th>
                </tr>
                {comparison_rows}
            </table>
        </div>
        """

    # Combine all sections
    html_content = f"""
    <html>
    <head>
        <title>SFData Validation Report</title>
        {css_style}
    </head>
    <body>
        <h1>SFData Source-to-Target Validation Report</h1>

        {summary_html}
        {field_stats_html}

        <div class="section-title">Detailed Lead Comparisons</div>
        {lead_sections_html}
    </body>
    </html>
    """

    return html_content


def generate_dim_agent_report(comparison_df):
    """Generates HTML report for DimAgent validation"""

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Count statuses
    status_counts = comparison_df['Status'].value_counts().to_dict()

    # Generate report rows
    report_rows = ""
    for _, row in comparison_df.iterrows():
        status_class = "status-mismatch" if row['Status'] != 'Match' else "status-match"

        report_rows += f"""
        <tr class="{status_class}">
            <td>{row['AgentID']}</td>
            <td>{row.get('Name_Source', '')}</td>
            <td>{row.get('Name_Target', '')}</td>
            <td>{'✅' if row['Exists_In_Source'] else '❌'}</td>
            <td>{'✅' if row['Exists_In_Target'] else '❌'}</td>
            <td>{row.get('DocumentsModifiedCount', '')}</td>
            <td>{row.get('LastLoadDate', '')}</td>
            <td class="{status_class}">{row['Status']}</td>
        </tr>
        """

    # HTML template
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>DimAgent Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th, td {{ padding: 8px; text-align: left; border: 1px solid #ddd; }}
            th {{ background-color: #f2f2f2; }}
            .status-match {{ color: green; }}
            .status-mismatch {{ color: red; }}
            .summary {{ background-color: #f8f9fa; padding: 15px; border-radius: 5px; }}
            .row-mismatch {{ background-color: #f8d7da; }}
        </style>
    </head>
    <body>
        <h1>DimAgent Validation Report</h1>
        <p>Generated on: {timestamp}</p>

        <div class="summary">
            <h2>Summary</h2>
            <p><strong>Total Records:</strong> {len(comparison_df)}</p>
            <p><strong>Matches:</strong> {status_counts.get('Match', 0)}</p>
            <p><strong>Mismatches:</strong> {len(comparison_df) - status_counts.get('Match', 0)}</p>
            <p><strong>Missing in Source:</strong> {status_counts.get('Missing in Source', 0)}</p>
            <p><strong>Missing in Target:</strong> {status_counts.get('Missing in Target', 0)}</p>
            <p><strong>Name Mismatches:</strong> {status_counts.get('Name Mismatch', 0)}</p>
        </div>

        <h2>Detailed Comparison</h2>
        <table>
            <thead>
                <tr>
                    <th>AgentID</th>
                    <th>Source Name</th>
                    <th>Target Name</th>
                    <th>In Source</th>
                    <th>In Target</th>
                    <th>Doc Count</th>
                    <th>Last Load</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {report_rows}
            </tbody>
        </table>
    </body>
    </html>
    """

    return html_content


def generate_dim_asset_report(comparison_df):
    """Generates HTML report for DimAsset validation"""

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Count statuses
    status_counts = comparison_df['Status'].value_counts().to_dict()

    # Generate report rows
    report_rows = ""
    for _, row in comparison_df.iterrows():
        status_class = "status-mismatch" if row['Status'] != 'Match' else "status-match"

        report_rows += f"""
        <tr class="{status_class}">
            <td>{row['ProductDescription_Source']}</td>
            <td>{row['ProductDescription_Target']}</td>
            <td>{'✅' if row['Exists_In_Source'] else '❌'}</td>
            <td>{'✅' if row['Exists_In_Target'] else '❌'}</td>
            <td>{row.get('AssetKey', '')}</td>
            <td>{row.get('_watermark', '')}</td>
            <td>{row.get('_isdeleted', '')}</td>
            <td>{row.get('_auditstarteventkey', '')}</td>
            <td class="{status_class}">{row['Status']}</td>
        </tr>
        """

    # HTML template
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>DimAsset Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th, td {{ padding: 8px; text-align: left; border: 1px solid #ddd; }}
            th {{ background-color: #f2f2f2; }}
            .status-match {{ color: green; }}
            .status-mismatch {{ color: red; }}
            .summary {{ background-color: #f8f9fa; padding: 15px; border-radius: 5px; }}
            .row-mismatch {{ background-color: #f8d7da; }}
        </style>
    </head>
    <body>
        <h1>DimAsset Validation Report</h1>
        <p>Generated on: {timestamp}</p>

        <div class="summary">
            <h2>Summary</h2>
            <p><strong>Total Records:</strong> {len(comparison_df)}</p>
            <p><strong>Matches:</strong> {status_counts.get('Match', 0)}</p>
            <p><strong>Mismatches:</strong> {len(comparison_df) - status_counts.get('Match', 0)}</p>
            <p><strong>Missing in Source:</strong> {status_counts.get('Missing in Source', 0)}</p>
            <p><strong>Missing in Target:</strong> {status_counts.get('Missing in Target', 0)}</p>
            <p><strong>ProductDescription Mismatches:</strong> {status_counts.get('ProductDescription Mismatch', 0)}</p>
        </div>

        <h2>Detailed Comparison</h2>
        <table>
            <thead>
                <tr>
                    <th>Source ProductDescription</th>
                    <th>Target ProductDescription</th>
                    <th>In Source</th>
                    <th>In Target</th>
                    <th>AssetKey</th>
                    <th>Watermark</th>
                    <th>IsDeleted</th>
                    <th>AuditStartEventKey</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {report_rows}
            </tbody>
        </table>
    </body>
    </html>
    """

    return html_content


def generate_dim_contact_report(comparison_df):
    """Generates an optimized HTML report for DimContact validation with summary and limited mismatch/match records"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_contact_ids = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'ContactID_Source'].fillna(comparison_df['ContactID_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>DimContact Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>DimContact Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ContactIDs:</b> {", ".join(str(cid) for cid in mismatched_contact_ids)}</p>
        <hr>
    """

    # Sample Mismatched/Missing Records (up to 5)
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        sample_mismatch_df = mismatch_df.sample(n=min(5, len(mismatch_df)), random_state=42)
        html_content += "<h2>Sample Mismatched/Missing Contact Details (Up to 5 Records)</h2>"
        mismatch_rows = []
        for _, row in sample_mismatch_df.iterrows():
            contact_id = row['ContactID_Source'] if pd.notna(row['ContactID_Source']) else row['ContactID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{row.get('ContactKey_Target', 'N/A')}</td>
                    <td>{contact_id}</td>
                    <td>{row.get('UserID_Source', 'N/A')}</td>
                    <td>{row.get('UserID_Target', 'N/A')}</td>
                    <td>{row.get('Active_Source', 'N/A')}</td>
                    <td>{row.get('Active_Target', 'N/A')}</td>
                    <td>{row.get('Certified_Source', 'N/A')}</td>
                    <td>{row.get('Certified_Target', 'N/A')}</td>
                    <td>{row.get('PostalCode_Source', 'N/A')}</td>
                    <td>{row.get('PostalCode_Target', 'N/A')}</td>
                    <td>{row.get('Segment_Source', 'N/A')}</td>
                    <td>{row.get('Segment_Target', 'N/A')}</td>
                    <td>{row.get('Qualified_Source', 'N/A')}</td>
                    <td>{row.get('Qualified_Target', 'N/A')}</td>
                    <td>{row.get('Type_Source', 'N/A')}</td>
                    <td>{row.get('Type_Target', 'N/A')}</td>
                    <td>{row.get('Deactivated_Source', 'N/A')}</td>
                    <td>{row.get('Deactivated_Target', 'N/A')}</td>
                    <td>{row.get('DeactivationReason_Source', 'N/A')}</td>
                    <td>{row.get('DeactivationReason_Target', 'N/A')}</td>
                    <td>{row.get('DeactivationDate_Source', 'N/A')}</td>
                    <td>{row.get('DeactivationDate_Target', 'N/A')}</td>
                    <td>{row.get('Tier_Source', 'N/A')}</td>
                    <td>{row.get('Tier_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>ContactKey</th>
                    <th>ContactID</th>
                    <th>UserID Source</th>
                    <th>UserID Target</th>
                    <th>Active Source</th>
                    <th>Active Target</th>
                    <th>Certified Source</th>
                    <th>Certified Target</th>
                    <th>PostalCode Source</th>
                    <th>PostalCode Target</th>
                    <th>Segment Source</th>
                    <th>Segment Target</th>
                    <th>Qualified Source</th>
                    <th>Qualified Target</th>
                    <th>Type Source</th>
                    <th>Type Target</th>
                    <th>Deactivated Source</th>
                    <th>Deactivated Target</th>
                    <th>DeactivationReason Source</th>
                    <th>DeactivationReason Target</th>
                    <th>DeactivationDate Source</th>
                    <th>DeactivationDate Target</th>
                    <th>Tier Source</th>
                    <th>Tier Target</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # Sample Matching Records (up to 5)
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        sample_match_df = match_df.sample(n=min(5, len(match_df)), random_state=42)
        html_content += "<h2>Sample Matching Contact Details (Up to 5 Records)</h2>"
        match_rows = []
        for _, row in sample_match_df.iterrows():
            contact_id = row['ContactID_Source']
            match_rows.append(f"""
                <tr>
                    <td>{row['ContactKey_Target']}</td>
                    <td>{contact_id}</td>
                    <td>{row['UserID_Source']}</td>
                    <td>{row['UserID_Target']}</td>
                    <td>{row['Active_Source']}</td>
                    <td>{row['Active_Target']}</td>
                    <td>{row['Certified_Source']}</td>
                    <td>{row['Certified_Target']}</td>
                    <td>{row['PostalCode_Source']}</td>
                    <td>{row['PostalCode_Target']}</td>
                    <td>{row['Segment_Source']}</td>
                    <td>{row['Segment_Target']}</td>
                    <td>{row['Qualified_Source']}</td>
                    <td>{row['Qualified_Target']}</td>
                    <td>{row['Type_Source']}</td>
                    <td>{row['Type_Target']}</td>
                    <td>{row['Deactivated_Source']}</td>
                    <td>{row['Deactivated_Target']}</td>
                    <td>{row['DeactivationReason_Source']}</td>
                    <td>{row['DeactivationReason_Target']}</td>
                    <td>{row['DeactivationDate_Source']}</td>
                    <td>{row['DeactivationDate_Target']}</td>
                    <td>{row['Tier_Source']}</td>
                    <td>{row['Tier_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>ContactKey</th>
                    <th>ContactID</th>
                    <th>UserID Source</th>
                    <th>UserID Target</th>
                    <th>Active Source</th>
                    <th>Active Target</th>
                    <th>Certified Source</th>
                    <th>Certified Target</th>
                    <th>PostalCode Source</th>
                    <th>PostalCode Target</th>
                    <th>Segment Source</th>
                    <th>Segment Target</th>
                    <th>Qualified Source</th>
                    <th>Qualified Target</th>
                    <th>Type Source</th>
                    <th>Type Target</th>
                    <th>Deactivated Source</th>
                    <th>Deactivated Target</th>
                    <th>DeactivationReason Source</th>
                    <th>DeactivationReason Target</th>
                    <th>DeactivationDate Source</th>
                    <th>DeactivationDate Target</th>
                    <th>Tier Source</th>
                    <th>Tier Target</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_mkt_dim_asset_report(comparison_df):
    """
    Generate an optimized HTML report with summary, mismatched/missing AssetIDs,
    and a sample of matching records for visualization.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_asset_ids = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'AssetID_Source'].fillna(comparison_df['AssetID_Target']).unique()

    # Start timing for optimization tracking
    start_time = time.time()

    # Generate the HTML header with summary
    html_content = f"""
    <html>
    <head>
        <title>mkt.DimAsset Data Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>mkt.DimAsset Data Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched AssetIDs:</b> {", ".join(str(aid) for aid in mismatched_asset_ids)}</p>
        <hr>
    """

    # Section 1: Mismatched or Missing Records
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing Asset Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            asset_id = row['AssetID_Source'] if pd.notna(row['AssetID_Source']) else row['AssetID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{asset_id}</td>
                    <td>{row['AssetType_Source']}</td>
                    <td>{row['AssetType_Target']}</td>
                    <td>{row['AssetGroup_Source']}</td>
                    <td>{row['AssetGroup_Target']}</td>
                    <td>{row['PairedDate_Source']}</td>
                    <td>{row['PairedDate_Target']}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)

        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>AssetID</th>
                    <th>Source Type</th>
                    <th>Target Type</th>
                    <th>Source Group</th>
                    <th>Target Group</th>
                    <th>Source Date</th>
                    <th>Target Date</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # Section 2: Sample of Matching Records (up to 5)
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        # Sample up to 5 matching records
        sample_match_df = match_df.sample(n=min(5, len(match_df)), random_state=42)  # random_state for reproducibility
        html_content += "<h2>Sample Matching Asset Details (Up to 5 Records)</h2>"
        match_rows = []
        for _, row in sample_match_df.iterrows():
            asset_id = row['AssetID_Source']  # For matches, AssetID_Source and AssetID_Target are the same
            match_rows.append(f"""
                <tr>
                    <td>{asset_id}</td>
                    <td>{row['AssetType_Source']}</td>
                    <td>{row['AssetType_Target']}</td>
                    <td>{row['AssetGroup_Source']}</td>
                    <td>{row['AssetGroup_Target']}</td>
                    <td>{row['PairedDate_Source']}</td>
                    <td>{row['PairedDate_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)

        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>AssetID</th>
                    <th>Source Type</th>
                    <th>Target Type</th>
                    <th>Source Group</th>
                    <th>Target Group</th>
                    <th>Source Date</th>
                    <th>Target Date</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"

    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_dim_document_status_report(comparison_df):
    """Generates an HTML report for DimDocumentStatus validation showing all records"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_document_statuses = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'DocumentStatus_Source'].fillna(comparison_df['DocumentStatus_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>DimDocumentStatus Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>DimDocumentStatus Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched DocumentStatus Values:</b> {", ".join(str(ds) for ds in mismatched_document_statuses)}</p>
        <hr>
    """

    # All Mismatched/Missing Records
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing DocumentStatus Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            document_status = row['DocumentStatus_Source'] if pd.notna(row['DocumentStatus_Source']) else row[
                'DocumentStatus_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{row.get('DocumentStatusKey_Target', 'N/A')}</td>
                    <td>{document_status}</td>
                    <td>{row.get('DocumentStatus_Source', 'N/A')}</td>
                    <td>{row.get('DocumentStatus_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>DocumentStatusKey</th>
                    <th>DocumentStatus</th>
                    <th>Source DocumentStatus</th>
                    <th>Target DocumentStatus</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # All Matching Records
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>Matching DocumentStatus Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            document_status = row['DocumentStatus_Source']
            match_rows.append(f"""
                <tr>
                    <td>{row['DocumentStatusKey_Target']}</td>
                    <td>{document_status}</td>
                    <td>{row['DocumentStatus_Source']}</td>
                    <td>{row['DocumentStatus_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>DocumentStatusKey</th>
                    <th>DocumentStatus</th>
                    <th>Source DocumentStatus</th>
                    <th>Target DocumentStatus</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_dim_asset_group_report(comparison_df):
    """Generates an HTML report for DimAssetGroup validation showing all records"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_asset_groups = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'AssetGroupName_Source'].fillna(comparison_df['AssetGroupName_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>DimAssetGroup Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>DimAssetGroup Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched AssetGroupNames:</b> {", ".join(str(ag) for ag in mismatched_asset_groups)}</p>
        <hr>
    """

    # All Mismatched/Missing Records
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing AssetGroup Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            asset_group_name = row['AssetGroupName_Source'] if pd.notna(row['AssetGroupName_Source']) else row[
                'AssetGroupName_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{row.get('AssetGroupKey_Target', 'N/A')}</td>
                    <td>{asset_group_name}</td>
                    <td>{row.get('AssetGroup_Source', 'N/A')}</td>
                    <td>{row.get('AssetGroup_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>AssetGroupKey</th>
                    <th>AssetGroupName</th>
                    <th>Source AssetGroup</th>
                    <th>Target AssetGroup</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # All Matching Records
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>Matching AssetGroup Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            asset_group_name = row['AssetGroupName_Source']
            match_rows.append(f"""
                <tr>
                    <td>{row['AssetGroupKey_Target']}</td>
                    <td>{asset_group_name}</td>
                    <td>{row['AssetGroup_Source']}</td>
                    <td>{row['AssetGroup_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>AssetGroupKey</th>
                    <th>AssetGroupName</th>
                    <th>Source AssetGroup</th>
                    <th>Target AssetGroup</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_dim_document_type_report(comparison_df):
    """Generates an HTML report for DimDocumentType validation showing all records"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_document_types = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'DocumentType_Source'].fillna(comparison_df['DocumentType_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>DimDocumentType Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>DimDocumentType Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched DocumentTypes:</b> {", ".join(str(dt) for dt in mismatched_document_types)}</p>
        <hr>
    """

    # All Mismatched/Missing Records
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing DocumentType Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            document_type = row['DocumentType_Source'] if pd.notna(row['DocumentType_Source']) else row[
                'DocumentType_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{row.get('DocumentTypeKey_Target', 'N/A')}</td>
                    <td>{document_type}</td>
                    <td>{row.get('DocumentType_Source', 'N/A')}</td>
                    <td>{row.get('DocumentType_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>DocumentTypeKey</th>
                    <th>DocumentType</th>
                    <th>Source DocumentType</th>
                    <th>Target DocumentType</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # All Matching Records
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>Matching DocumentType Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            document_type = row['DocumentType_Source']
            match_rows.append(f"""
                <tr>
                    <td>{row['DocumentTypeKey_Target']}</td>
                    <td>{document_type}</td>
                    <td>{row['DocumentType_Source']}</td>
                    <td>{row['DocumentType_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>DocumentTypeKey</th>
                    <th>DocumentType</th>
                    <th>Source DocumentType</th>
                    <th>Target DocumentType</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_dim_product_report(comparison_df):
    """Generates an HTML report for DimProduct validation showing all records"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_product_ids = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'ProductID_Source'].fillna(comparison_df['ProductID_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>DimProduct Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>DimProduct Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ProductIDs:</b> {", ".join(str(pid) for pid in mismatched_product_ids)}</p>
        <hr>
    """

    # All Mismatched/Missing Records
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing Product Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            product_id = row['ProductID_Source'] if pd.notna(row['ProductID_Source']) else row['ProductID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{row.get('ProductKey_Target', 'N/A')}</td>
                    <td>{product_id}</td>
                    <td>{row.get('ProductCode_Source', 'N/A')}</td>
                    <td>{row.get('ProductCode_Target', 'N/A')}</td>
                    <td>{row.get('Name_Source', 'N/A')}</td>
                    <td>{row.get('Name_Target', 'N/A')}</td>
                    <td>{row.get('Description_Source', 'N/A')}</td>
                    <td>{row.get('Description_Target', 'N/A')}</td>
                    <td>{row.get('DeviceTypeCode_Source', 'N/A')}</td>
                    <td>{row.get('DeviceTypeCode_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>ProductKey</th>
                    <th>ProductID</th>
                    <th>Source ProductCode</th>
                    <th>Target ProductCode</th>
                    <th>Source Name</th>
                    <th>Target Name</th>
                    <th>Source Description</th>
                    <th>Target Description</th>
                    <th>Source DeviceTypeCode</th>
                    <th>Target DeviceTypeCode</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # All Matching Records
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>Matching Product Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            product_id = row['ProductID_Source']
            match_rows.append(f"""
                <tr>
                    <td>{row['ProductKey_Target']}</td>
                    <td>{product_id}</td>
                    <td>{row['ProductCode_Source']}</td>
                    <td>{row['ProductCode_Target']}</td>
                    <td>{row['Name_Source']}</td>
                    <td>{row['Name_Target']}</td>
                    <td>{row['Description_Source']}</td>
                    <td>{row['Description_Target']}</td>
                    <td>{row['DeviceTypeCode_Source']}</td>
                    <td>{row['DeviceTypeCode_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>ProductKey</th>
                    <th>ProductID</th>
                    <th>Source ProductCode</th>
                    <th>Target ProductCode</th>
                    <th>Source Name</th>
                    <th>Target Name</th>
                    <th>Source Description</th>
                    <th>Target Description</th>
                    <th>Source DeviceTypeCode</th>
                    <th>Target DeviceTypeCode</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_dim_trans_union_response_report(comparison_df):
    """Generates an HTML report for DimTransUnionResponse validation with total matches/mismatches and 5 sample records each"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = sum(status_counts.get(status, 0) for status in ['Data Mismatch', 'Missing in Source', 'Missing in Target'])

    html_content = f"""
    <html>
    <head>
        <title>DimTransUnionResponse Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>DimTransUnionResponse Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <hr>
    """

    # Sample Mismatched/Missing Records (up to 5)
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        sample_mismatch_df = mismatch_df.sample(n=min(5, len(mismatch_df)), random_state=42)
        html_content += "<h2>Sample Mismatched/Missing TransUnionResponse Details (Up to 5 Records)</h2>"
        mismatch_rows = []
        for _, row in sample_mismatch_df.iterrows():
            response_id = row['TransUnionResponseID_Source'] if pd.notna(row['TransUnionResponseID_Source']) else row[
                'TransUnionResponseID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{row.get('TransUnionResponseKey_Target', 'N/A')}</td>
                    <td>{response_id}</td>
                    <td>{row.get('RiskCode_Source', 'N/A')}</td>
                    <td>{row.get('RiskCode_Target', 'N/A')}</td>
                    <td>{row.get('Name_Source', 'N/A')}</td>
                    <td>{row.get('Name_Target', 'N/A')}</td>
                    <td>{row.get('Description_Source', 'N/A')}</td>
                    <td>{row.get('Description_Target', 'N/A')}</td>
                    <td>{row.get('Result_Source', 'N/A')}</td>
                    <td>{row.get('Result_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>TransUnionResponseKey</th>
                    <th>TransUnionResponseID</th>
                    <th>Source RiskCode</th>
                    <th>Target RiskCode</th>
                    <th>Source Name</th>
                    <th>Target Name</th>
                    <th>Source Description</th>
                    <th>Target Description</th>
                    <th>Source Result</th>
                    <th>Target Result</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    # Sample Matching Records (up to 5)
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        sample_match_df = match_df.sample(n=min(5, len(match_df)), random_state=42)
        html_content += "<h2>Sample Matching TransUnionResponse Details (Up to 5 Records)</h2>"
        match_rows = []
        for _, row in sample_match_df.iterrows():
            response_id = row['TransUnionResponseID_Source']
            match_rows.append(f"""
                <tr>
                    <td>{row['TransUnionResponseKey_Target']}</td>
                    <td>{response_id}</td>
                    <td>{row['RiskCode_Source']}</td>
                    <td>{row['RiskCode_Target']}</td>
                    <td>{row['Name_Source']}</td>
                    <td>{row['Name_Target']}</td>
                    <td>{row['Description_Source']}</td>
                    <td>{row['Description_Target']}</td>
                    <td>{row['Result_Source']}</td>
                    <td>{row['Result_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>TransUnionResponseKey</th>
                    <th>TransUnionResponseID</th>
                    <th>Source RiskCode</th>
                    <th>Target RiskCode</th>
                    <th>Source Name</th>
                    <th>Target Name</th>
                    <th>Source Description</th>
                    <th>Target Description</th>
                    <th>Source Result</th>
                    <th>Target Result</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_fact_lead_values_report(comparison_df, comparison_date):
    """Generates an HTML report for FactLead validation showing all records, matches first then mismatches"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)
    mismatched_lead_ids = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'LeadID_Source'].fillna(comparison_df['LeadID_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>FactLead Value Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>FactLead Value Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Comparison Date:</b> {comparison_date}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched LeadIDs:</b> {", ".join(str(lid) for lid in mismatched_lead_ids)}</p>
        <hr>
    """

    # Matching Records (all)
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>All Matching FactLead Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            lead_id = row['LeadID_Source']
            match_rows.append(f"""
                <tr>
                    <td>{lead_id}</td>
                    <td>{row.get('LeadDate_Source', 'N/A')}</td>
                    <td>{row.get('LeadDateKey_Target', 'N/A')}</td>
                    <td>{row.get('LeadCampaign_Source', 'N/A')}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td>{row.get('ContactID_Source', 'N/A')}</td>
                    <td>{row.get('ContactKey_Target', 'N/A')}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>LeadID</th>
                    <th>Source LeadDate</th>
                    <th>Target LeadDateKey</th>
                    <th>Source LeadCampaign</th>
                    <th>Target CampaignKey</th>
                    <th>Source ContactID</th>
                    <th>Target ContactKey</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    # Mismatched/Missing Records (all)
    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>All Mismatched/Missing FactLead Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            lead_id = row['LeadID_Source'] if pd.notna(row['LeadID_Source']) else row['LeadID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{lead_id}</td>
                    <td>{row.get('LeadDate_Source', 'N/A')}</td>
                    <td>{row.get('LeadDateKey_Target', 'N/A')}</td>
                    <td>{row.get('LeadCampaign_Source', 'N/A')}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td>{row.get('ContactID_Source', 'N/A')}</td>
                    <td>{row.get('ContactKey_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>LeadID</th>
                    <th>Source LeadDate</th>
                    <th>Target LeadDateKey</th>
                    <th>Source LeadCampaign</th>
                    <th>Target CampaignKey</th>
                    <th>Source ContactID</th>
                    <th>Target ContactKey</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_fact_order_values_report(comparison_df, comparison_date):
    """Generates an HTML report for FactOrder validation showing all records, matches first"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = sum(status_counts.get(s, 0) for s in ['Data Mismatch', 'Missing in Source', 'Missing in Target'])
    mismatched_order_ids = \
        comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])][
            'OrderID_Source'].fillna(comparison_df['OrderID_Target']).unique()

    html_content = f"""
    <html>
    <head>
        <title>FactOrder Value Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>FactOrder Value Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Comparison Date:</b> {comparison_date}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched OrderIDs:</b> {", ".join(str(oid) for oid in mismatched_order_ids)}</p>
        <hr>
    """

    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>All Matching FactOrder Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            order_id = row['OrderID_Source']
            match_rows.append(f"""
                <tr>
                    <td>{order_id}</td>
                    <td>{row.get('OrderDate_Source', 'N/A')}</td>
                    <td>{row.get('OrderDateKey_Target', 'N/A')}</td>
                    <td>{row.get('LeadDate_Source', 'N/A')}</td>
                    <td>{row.get('LeadDateKey_Target', 'N/A')}</td>
                    <td>{row.get('LeadID_Source', 'N/A')}</td>
                    <td>{row.get('LeadID_Target', 'N/A')}</td>
                    <td>{row.get('AssetID_Source', 'N/A')}</td>
                    <td>{row.get('AssetID_Target', 'N/A')}</td>
                    <td>{row.get('ContactID_Source', 'N/A')}</td>
                    <td>{row.get('ContactID_Target', 'N/A')}</td>
                    <td>{row.get('LeadCampaign_Source', 'N/A')}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>OrderID</th>
                    <th>Source OrderDate</th>
                    <th>Target OrderDateKey</th>
                    <th>Source LeadDate</th>
                    <th>Target LeadDateKey</th>
                    <th>Source LeadID</th>
                    <th>Target LeadID</th>
                    <th>Source AssetID</th>
                    <th>Target AssetID</th>
                    <th>Source ContactID</th>
                    <th>Target ContactID</th>
                    <th>Source LeadCampaign</th>
                    <th>Target CampaignKey</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    mismatch_df = comparison_df[
        comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>All Mismatched/Missing FactOrder Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            order_id = row['OrderID_Source'] if pd.notna(row['OrderID_Source']) else row['OrderID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{order_id}</td>
                    <td>{row.get('OrderDate_Source', 'N/A')}</td>
                    <td>{row.get('OrderDateKey_Target', 'N/A')}</td>
                    <td>{row.get('LeadDate_Source', 'N/A')}</td>
                    <td>{row.get('LeadDateKey_Target', 'N/A')}</td>
                    <td>{row.get('LeadID_Source', 'N/A')}</td>
                    <td>{row.get('LeadID_Target', 'N/A')}</td>
                    <td>{row.get('AssetID_Source', 'N/A')}</td>
                    <td>{row.get('AssetID_Target', 'N/A')}</td>
                    <td>{row.get('ContactID_Source', 'N/A')}</td>
                    <td>{row.get('ContactID_Target', 'N/A')}</td>
                    <td>{row.get('LeadCampaign_Source', 'N/A')}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>OrderID</th>
                    <th>Source OrderDate</th>
                    <th>Target OrderDateKey</th>
                    <th>Source LeadDate</th>
                    <th>Target LeadDateKey</th>
                    <th>Source LeadID</th>
                    <th>Target LeadID</th>
                    <th>Source AssetID</th>
                    <th>Target AssetID</th>
                    <th>Source ContactID</th>
                    <th>Target ContactID</th>
                    <th>Source LeadCampaign</th>
                    <th>Target CampaignKey</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


###### BELOW STARTS BDD CONVERSION RELATED WORK

def generate_count_report_html(source_table, target_table, source_count, target_count):
    """
    Generates HTML content for a count comparison report without a comparison date.
    Args:
        source_table (str): Name of the source table.
        target_table (str): Name of the target table.
        source_count (int): Count from the source table.
        target_count (int): Count from the target table.
    Returns:
        str: HTML content for the report.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "Match" if source_count == target_count else "Mismatch"
    status_class = "match" if status == "Match" else "mismatch"
    difference = abs(source_count - target_count)

    html_content = f"""
    <html>
    <head>
        <title>Count Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 50%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>Count Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Count Comparison</h2>
        <table>
            <tr><th>Source Table</th><td>{source_table}</td></tr>
            <tr><th>Target Table</th><td>{target_table}</td></tr>
            <tr><th>Source Count</th><td>{source_count}</td></tr>
            <tr><th>Target Count</th><td>{target_count}</td></tr>
            <tr><th>Difference</th><td>{difference}</td></tr>
            <tr><th>Status</th><td class='{status_class}'>{status}</td></tr>
        </table>
    </body>
    </html>
    """
    return html_content


def generate_count_report_with_date_html(source_table, target_table, source_count, target_count, comparison_date):
    """
    Generates HTML content for a count comparison report with a comparison date.
    Args:
        source_table (str): Name of the source table.
        target_table (str): Name of the target table.
        source_count (int): Count from the source table.
        target_count (int): Count from the target table.
        comparison_date (str): The date for which the counts are compared.
    Returns:
        str: HTML content for the report.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "Match" if source_count == target_count else "Mismatch"
    status_class = "match" if status == "Match" else "mismatch"
    difference = abs(source_count - target_count)

    html_content = f"""
    <html>
    <head>
        <title>Count Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 50%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>Count Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Comparison Date:</b> {comparison_date}</p>
        <h2>Count Comparison</h2>
        <table>
            <tr><th>Source Table</th><td>{source_table}</td></tr>
            <tr><th>Target Table</th><td>{target_table}</td></tr>
            <tr><th>Source Count</th><td>{source_count}</td></tr>
            <tr><th>Target Count</th><td>{target_count}</td></tr>
            <tr><th>Difference</th><td>{difference}</td></tr>
            <tr><th>Status</th><td class='{status_class}'>{status}</td></tr>
        </table>
    </body>
    </html>
    """
    return html_content


def generate_html_report_only_missing_records(result_df):
    """
    Generate an HTML report showing only mismatched rows.
    :param result_df: The DataFrame containing comparison results.
    :return: HTML string representing the validation result.
    """
    result_df = result_df.where(pd.notna(result_df), None)  # Replace NaN with None
    match_count = (result_df['Match_Status'] == 'Match').sum()
    mismatch_df = result_df[result_df['Match_Status'] == 'Mismatch']
    mismatch_count = len(mismatch_df)

    # Use a more manual HTML table construction to avoid pandas styling issues
    if mismatch_df.empty:
        html_table = "<p>No mismatches found.</p>"
    else:
        html_table = """
        <table>
        <thead>
        <tr>
        """
        # Add column headers
        for col in mismatch_df.columns:
            html_table += f"<th>{col}</th>"
        html_table += "</tr></thead><tbody>"

        # Add mismatched rows
        for index, row in mismatch_df.iterrows():
            html_table += "<tr class='mismatch'>"
            html_table += f"<td>{index}</td>"  # Include the index
            for col in mismatch_df.columns:
                html_table += f"<td>{row[col]}</td>"
            html_table += "</tr>"

        html_table += "</tbody></table>"

    html_content = f"""
    <html>
    <head>
        <title>Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>Validation Report</h1>
        <p><b>Matched Rows:</b> {match_count}</p>
        <p><b>Mismatched Rows:</b> {mismatch_count}</p>
        <h2>Mismatched Records</h2>
        {html_table}
    </body>
    </html>
    """
    return html_content




def generate_mkt_dim_campaign_report(comparison_df):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source', 0) + status_counts.get('Missing in Target', 0)
    mismatched_campaign_ids = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]['CampaignID_Source'].fillna(comparison_df['CampaignID_Target']).unique()

    start_time = time.time()

    html_content = f"""
    <html>
    <head>
        <title>mkt.DimCampaign Data Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            .table-container {{
                overflow-x: auto;
                margin-bottom: 20px;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
                margin-bottom: 20px;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
                min-width: 120px;
            }}
            th {{
                background-color: #3498db;
                color: white;
            }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>mkt.DimCampaign Data Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched CampaignIDs:</b> {", ".join(str(cid) for cid in mismatched_campaign_ids)}</p>
        <hr>
    """

    # Mismatch Section (limit to 100 records to avoid overwhelming the report)
    mismatch_df = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])].head(100)
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing Campaign Details (Up to 100 Records)</h2><div class='table-container'><table><thead><tr>"
        for col in mismatch_df.columns:
            html_content += f"<th>{col}</th>"
        html_content += "</tr></thead><tbody>"

        for _, row in mismatch_df.iterrows():
            html_content += "<tr>"
            for col in mismatch_df.columns:
                val = row[col]
                class_name = 'mismatch' if col == 'Status' else ''
                html_content += f"<td class='{class_name}'>{val}</td>"
            html_content += "</tr>"

        html_content += "</tbody></table></div>"

    # Match Section
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        sample_match_df = match_df.sample(n=min(5, len(match_df)), random_state=42)
        html_content += "<h2>Sample Matching Campaign Details (Up to 5 Records)</h2><div class='table-container'><table><thead><tr>"
        for col in sample_match_df.columns:
            html_content += f"<th>{col}</th>"
        html_content += "</tr></thead><tbody>"

        for _, row in sample_match_df.iterrows():
            html_content += "<tr>"
            for col in sample_match_df.columns:
                val = row[col]
                class_name = 'match' if col == 'Status' else ''
                html_content += f"<td class='{class_name}'>{val}</td>"
            html_content += "</tr>"

        html_content += "</tbody></table></div>"

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content


def generate_mkt_dim_contact_report(comparison_df):
    """
    Generate an optimized HTML report with summary, mismatched/missing ContactIDs,
    and a sample of matching records for visualization.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source', 0) + status_counts.get('Missing in Target', 0)
    mismatched_contact_ids = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]['ContactID_Source'].fillna(comparison_df['ContactID_Target']).unique()

    # Start timing for optimization tracking
    start_time = time.time()

    # Generate the HTML header with summary
    html_content = f"""
    <html>
    <head>
        <title>mkt.DimContact Data Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            .table-container {{ overflow-x: auto; margin-bottom: 20px; }}
            table {{ border-collapse: collapse; width: 100%; min-width: 2000px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; white-space: nowrap; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>mkt.DimContact Data Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ContactIDs:</b> {", ".join(str(cid) for cid in mismatched_contact_ids)}</p>
        <hr>
    """

    # Section 1: Mismatched or Missing Records
    mismatch_df = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]
    if not mismatch_df.empty:
        html_content += "<h2>Mismatched/Missing Contact Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            contact_id = row['ContactID_Source'] if pd.notna(row['ContactID_Source']) else row['ContactID_Target']
            mismatch_rows.append(f"""
                <tr>
                    <td>{contact_id}</td>
                    <td>{row['UserID_Source']}</td>
                    <td>{row['UserID_Target']}</td>
                    <td>{row['Active_Source']}</td>
                    <td>{row['Active_Target']}</td>
                    <td>{row['Certified_Source']}</td>
                    <td>{row['Certified_Target']}</td>
                    <td>{row['PostalCode_Source']}</td>
                    <td>{row['PostalCode_Target']}</td>
                    <td>{row['State_Source']}</td>
                    <td>{row['State_Target']}</td>
                    <td>{row['Qualified_Source']}</td>
                    <td>{row['Qualified_Target']}</td>
                    <td>{row['Type_Source']}</td>
                    <td>{row['Type_Target']}</td>
                    <td>{row['Deactivated_Source']}</td>
                    <td>{row['Deactivated_Target']}</td>
                    <td>{row['DeactivationReason_Source']}</td>
                    <td>{row['DeactivationReason_Target']}</td>
                    <td>{row['DeactivationDate_Source']}</td>
                    <td>{row['DeactivationDate_Target']}</td>
                    <td>{row['Channel_Source']}</td>
                    <td>{row['Channel_Target']}</td>
                    <td>{row['PCAOccurance_Source']}</td>
                    <td>{row['PCAOccurance_Target']}</td>
                    <td>{row['PCADate_Source']}</td>
                    <td>{row['PCADate_Target']}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)

        html_content += f"""
        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th>ContactID</th>
                        <th>Source UserID</th>
                        <th>Target UserID</th>
                        <th>Source Active</th>
                        <th>Target Active</th>
                        <th>Source Certified</th>
                        <th>Target Certified</th>
                        <th>Source PostalCode</th>
                        <th>Target PostalCode</th>
                        <th>Source State</th>
                        <th>Target State</th>
                        <th>Source Qualified</th>
                        <th>Target Qualified</th>
                        <th>Source Type</th>
                        <th>Target Type</th>
                        <th>Source Deactivated</th>
                        <th>Target Deactivated</th>
                        <th>Source Deactivation Reason</th>
                        <th>Target Deactivation Reason</th>
                        <th>Source Deactivation Date</th>
                        <th>Target Deactivation Date</th>
                        <th>Source Channel</th>
                        <th>Target Channel</th>
                        <th>Source PCA Occurance</th>
                        <th>Target PCA Occurance</th>
                        <th>Source PCA Date</th>
                        <th>Target PCA Date</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>{"".join(mismatch_rows)}</tbody>
            </table>
        </div>
        """

    # Section 2: Sample of Matching Records (up to 5)
    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        # Sample up to 5 matching records
        sample_match_df = match_df.sample(n=min(5, len(match_df)), random_state=42)  # random_state for reproducibility
        html_content += "<h2>Sample Matching Contact Details (Up to 5 Records)</h2>"
        match_rows = []
        for _, row in sample_match_df.iterrows():
            contact_id = row['ContactID_Source']  # For matches, ContactID_Source and ContactID_Target are the same
            match_rows.append(f"""
                <tr>
                    <td>{contact_id}</td>
                    <td>{row['UserID_Source']}</td>
                    <td>{row['UserID_Target']}</td>
                    <td>{row['Active_Source']}</td>
                    <td>{row['Active_Target']}</td>
                    <td>{row['Certified_Source']}</td>
                    <td>{row['Certified_Target']}</td>
                    <td>{row['PostalCode_Source']}</td>
                    <td>{row['PostalCode_Target']}</td>
                    <td>{row['State_Source']}</td>
                    <td>{row['State_Target']}</td>
                    <td>{row['Qualified_Source']}</td>
                    <td>{row['Qualified_Target']}</td>
                    <td>{row['Type_Source']}</td>
                    <td>{row['Type_Target']}</td>
                    <td>{row['Deactivated_Source']}</td>
                    <td>{row['Deactivated_Target']}</td>
                    <td>{row['DeactivationReason_Source']}</td>
                    <td>{row['DeactivationReason_Target']}</td>
                    <td>{row['DeactivationDate_Source']}</td>
                    <td>{row['DeactivationDate_Target']}</td>
                    <td>{row['Channel_Source']}</td>
                    <td>{row['Channel_Target']}</td>
                    <td>{row['PCAOccurance_Source']}</td>
                    <td>{row['PCAOccurance_Target']}</td>
                    <td>{row['PCADate_Source']}</td>
                    <td>{row['PCADate_Target']}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)

        html_content += f"""
        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th>ContactID</th>
                        <th>Source UserID</th>
                        <th>Target UserID</th>
                        <th>Source Active</th>
                        <th>Target Active</th>
                        <th>Source Certified</th>
                        <th>Target Certified</th>
                        <th>Source PostalCode</th>
                        <th>Target PostalCode</th>
                        <th>Source State</th>
                        <th>Target State</th>
                        <th>Source Qualified</th>
                        <th>Target Qualified</th>
                        <th>Source Type</th>
                        <th>Target Type</th>
                        <th>Source Deactivated</th>
                        <th>Target Deactivated</th>
                        <th>Source Deactivation Reason</th>
                        <th>Target Deactivation Reason</th>
                        <th>Source Deactivation Date</th>
                        <th>Target Deactivation Date</th>
                        <th>Source Channel</th>
                        <th>Target Channel</th>
                        <th>Source PCA Occurance</th>
                        <th>Target PCA Occurance</th>
                        <th>Source PCA Date</th>
                        <th>Target PCA Date</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>{"".join(match_rows)}</tbody>
            </table>
        </div>
        """

    html_content += "</body></html>"

    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content

def generate_dim_order_report(comparison_result, comparison_date):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_result['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source', 0) + status_counts.get('Missing in Target', 0)
    mismatched_order_ids = comparison_result[comparison_result['Status'].isin(['Data Mismatch', 'Missing in Source', 'Missing in Target'])]['OrderID_Source'].fillna(comparison_result['OrderID_Target']).unique()

    # Define columns to compare (excluding audit columns)
    compare_columns = ['OrderNumber', 'OrderDate', 'OrderStatus', 'Fulfillment', 'Channel', 'AssetType', 'AssetGroup', 'StatusSort']

    html_content = f"""
    <html>
    <head>
        <title>mkt.DimOrder Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #2c3e50; }}
            .table-container {{ overflow-x: auto; margin-bottom: 20px; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
            .na {{ color: #7f8c8d; }}
        </style>
    </head>
    <body>
        <h1>mkt.DimOrder Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Date:</b> {comparison_date}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_result)}</p>
        <p><b>Total Matches:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatches:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched OrderIDs:</b> {', '.join(str(oid) for oid in mismatched_order_ids)}</p>
        <hr>

        <!-- Detailed Comparison Section -->
        <h2>Detailed Comparison (Up to 100 Records)</h2>
        <div class='table-container'>
            <table>
                <thead>
                    <tr>
                        <th>OrderID</th>
                        {''.join(f'<th>{col}_Source</th><th>{col}_Target</th>' for col in compare_columns)}
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                {''.join(
                    '<tr>' +
                    f'<td>{row["OrderID_Source"] if pd.notna(row["OrderID_Source"]) else row["OrderID_Target"] or "N/A"}</td>' +
                    ''.join(
                        f'<td>{row[f"{col}_Source"] if pd.notna(row[f"{col}_Source"]) else "N/A"}</td>' +
                        f'<td>{row[f"{col}_Target"] if pd.notna(row[f"{col}_Target"]) else "N/A"}</td>'
                        for col in compare_columns
                    ) +
                    f'<td class="{("match" if row["Status"] == "Match" else "mismatch" if row["Status"] in ["Data Mismatch", "Missing in Source", "Missing in Target"] else "")}">{row["Status"]}</td>' +
                    '</tr>'
                    for _, row in comparison_result.head(100).iterrows()
                )}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """
    return html_content


def generate_fact_spend_report(comparison_df, comparison_date):
    """Generates an HTML report for FactSpend validation showing all records, matches first then mismatches"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Target', 0) + status_counts.get('Missing in Source', 0)
    mismatched_keys = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Target', 'Missing in Source'])]['SpendDateKey_Target'].fillna(comparison_df['DateKey_Source']).unique()

    html_content = f"""
    <html>
    <head>
        <title>FactSpend Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>FactSpend Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Comparison Date:</b> {comparison_date}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched SpendDateKeys:</b> {", ".join(str(key) for key in mismatched_keys)}</p>
        <hr>
    """

    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>All Matching FactSpend Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            spend_key = row['SpendDateKey_Target']
            match_rows.append(f"""
                <tr>
                    <td>{spend_key}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td>{row.get('TotalLeadCost_Target', 'N/A')}</td>
                    <td>{row.get('TotalLeadCost_Source', 'N/A')}</td>
                    <td>{row.get('TotalOrderCost_Target', 'N/A')}</td>
                    <td>{row.get('TotalOrderCost_Source', 'N/A')}</td>
                    <td>{row.get('TotalInstallCost_Target', 'N/A')}</td>
                    <td>{row.get('TotalInstallCost_Source', 'N/A')}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>SpendDateKey</th>
                    <th>CampaignKey</th>
                    <th>Target TotalLeadCost</th>
                    <th>Source TotalLeadCost</th>
                    <th>Target TotalOrderCost</th>
                    <th>Source TotalOrderCost</th>
                    <th>Target TotalInstallCost</th>
                    <th>Source TotalInstallCost</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    mismatch_df = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Target', 'Missing in Source'])]
    if not mismatch_df.empty:
        html_content += "<h2>All Mismatched/Missing FactSpend Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            spend_key = row['SpendDateKey_Target'] if pd.notna(row['SpendDateKey_Target']) else row['DateKey_Source']
            mismatch_rows.append(f"""
                <tr>
                    <td>{spend_key}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td>{row.get('TotalLeadCost_Target', 'N/A')}</td>
                    <td>{row.get('TotalLeadCost_Source', 'N/A')}</td>
                    <td>{row.get('TotalOrderCost_Target', 'N/A')}</td>
                    <td>{row.get('TotalOrderCost_Source', 'N/A')}</td>
                    <td>{row.get('TotalInstallCost_Target', 'N/A')}</td>
                    <td>{row.get('TotalInstallCost_Source', 'N/A')}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>SpendDateKey</th>
                    <th>CampaignKey</th>
                    <th>Target TotalLeadCost</th>
                    <th>Source TotalLeadCost</th>
                    <th>Target TotalOrderCost</th>
                    <th>Source TotalOrderCost</th>
                    <th>Target TotalInstallCost</th>
                    <th>Source TotalInstallCost</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content

def generate_fact_forecast_report(comparison_df, comparison_date):
    """Generates an HTML report for FactForecast validation showing all records, matches first then mismatches"""
    if comparison_df.empty:
        return "<html><body><h1>No Data to Report</h1></body></html>"

    start_time = time.time()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_df['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Target', 0) + status_counts.get('Missing in Source', 0)
    mismatched_keys = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Target', 'Missing in Source'])]['ForecastDateKey_Target'].fillna(comparison_df['DateID_Source']).unique()

    html_content = f"""
    <html>
    <head>
        <title>FactForecast Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1, h2 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; table-layout: fixed; word-wrap: break-word; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
        </style>
    </head>
    <body>
        <h1>FactForecast Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Comparison Date:</b> {comparison_date}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_df)}</p>
        <p><b>Total Matching Records:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatching Records:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <p><b>Mismatched ForecastDateKeys:</b> {", ".join(str(key) for key in mismatched_keys)}</p>
        <hr>
    """

    match_df = comparison_df[comparison_df['Status'] == 'Match']
    if not match_df.empty:
        html_content += "<h2>All Matching FactForecast Details</h2>"
        match_rows = []
        for _, row in match_df.iterrows():
            forecast_key = row['ForecastDateKey_Target']
            # Calculate Source ForecastLeadstoOrders with floor rounding
            source_leads = pd.to_numeric(row['ForecastLeads_Source'], errors='coerce')
            source_orders = pd.to_numeric(row['ForecastOrders_Source'], errors='coerce')
            source_leadstoorders = 0 if source_orders == 0 else int(np.floor(source_leads / source_orders)) if pd.notna(source_leads) and pd.notna(source_orders) else 'N/A'
            match_rows.append(f"""
                <tr>
                    <td>{forecast_key}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td>{row.get('ForecastAmount_Target', 'N/A')}</td>
                    <td>{row.get('ForecastAmount_Source', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerLead_Target', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerLead_Source', 'N/A')}</td>
                    <td>{row.get('ForecastLeads_Target', 'N/A')}</td>
                    <td>{row.get('ForecastLeads_Source', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerOrder_Target', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerOrder_Source', 'N/A')}</td>
                    <td>{row.get('ForecastOrders_Target', 'N/A')}</td>
                    <td>{row.get('ForecastOrders_Source', 'N/A')}</td>
                    <td>{row.get('ForecastLeadstoOrders_Target', 'N/A')}</td>
                    <td>{source_leadstoorders}</td>
                    <td class='match'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>ForecastDateKey</th>
                    <th>CampaignKey</th>
                    <th>Target ForecastAmount</th>
                    <th>Source ForecastAmount</th>
                    <th>Target ForecastCostPerLead</th>
                    <th>Source ForecastCostPerLead</th>
                    <th>Target ForecastLeads</th>
                    <th>Source ForecastLeads</th>
                    <th>Target ForecastCostPerOrder</th>
                    <th>Source ForecastCostPerOrder</th>
                    <th>Target ForecastOrders</th>
                    <th>Source ForecastOrders</th>
                    <th>Target ForecastLeadstoOrders</th>
                    <th>Source ForecastLeadstoOrders</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(match_rows)}</tbody>
        </table>
        """

    mismatch_df = comparison_df[comparison_df['Status'].isin(['Data Mismatch', 'Missing in Target', 'Missing in Source'])]
    if not mismatch_df.empty:
        html_content += "<h2>All Mismatched/Missing FactForecast Details</h2>"
        mismatch_rows = []
        for _, row in mismatch_df.iterrows():
            forecast_key = row['ForecastDateKey_Target'] if pd.notna(row['ForecastDateKey_Target']) else row['DateID_Source']
            # Calculate Source ForecastLeadstoOrders with floor rounding
            source_leads = pd.to_numeric(row['ForecastLeads_Source'], errors='coerce')
            source_orders = pd.to_numeric(row['ForecastOrders_Source'], errors='coerce')
            source_leadstoorders = 0 if source_orders == 0 else int(np.floor(source_leads / source_orders)) if pd.notna(source_leads) and pd.notna(source_orders) else 'N/A'
            mismatch_rows.append(f"""
                <tr>
                    <td>{forecast_key}</td>
                    <td>{row.get('CampaignKey_Target', 'N/A')}</td>
                    <td>{row.get('ForecastAmount_Target', 'N/A')}</td>
                    <td>{row.get('ForecastAmount_Source', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerLead_Target', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerLead_Source', 'N/A')}</td>
                    <td>{row.get('ForecastLeads_Target', 'N/A')}</td>
                    <td>{row.get('ForecastLeads_Source', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerOrder_Target', 'N/A')}</td>
                    <td>{row.get('ForecastCostPerOrder_Source', 'N/A')}</td>
                    <td>{row.get('ForecastOrders_Target', 'N/A')}</td>
                    <td>{row.get('ForecastOrders_Source', 'N/A')}</td>
                    <td>{row.get('ForecastLeadstoOrders_Target', 'N/A')}</td>
                    <td>{source_leadstoorders}</td>
                    <td class='mismatch'>{row['Status']}</td>
                </tr>
            """)
        html_content += f"""
        <table>
            <thead>
                <tr>
                    <th>ForecastDateKey</th>
                    <th>CampaignKey</th>
                    <th>Target ForecastAmount</th>
                    <th>Source ForecastAmount</th>
                    <th>Target ForecastCostPerLead</th>
                    <th>Source ForecastCostPerLead</th>
                    <th>Target ForecastLeads</th>
                    <th>Source ForecastLeads</th>
                    <th>Target ForecastCostPerOrder</th>
                    <th>Source ForecastCostPerOrder</th>
                    <th>Target ForecastOrders</th>
                    <th>Source ForecastOrders</th>
                    <th>Target ForecastLeadstoOrders</th>
                    <th>Source ForecastLeadstoOrders</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>{"".join(mismatch_rows)}</tbody>
        </table>
        """

    html_content += "</body></html>"
    print(f"Report generation took {time.time() - start_time:.2f} seconds")
    return html_content

def generate_alorica_reconciliation_report(comparison_result):
    """Generates HTML report for AloricaReconciliation validation"""

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_result['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0)

    compare_columns = [
        'UCID', 'BCD_EMPID', 'BCD_CALL_END', 'TIME_OF_CALL', 'BCD_CALL_DURATION1',
        'BCD_DISPOSITION', 'BCD_TFN', 'BCD_SOURCE_CODE', 'BCD_ANI', 'BCD_CALLER_FNAME',
        'BCD_CALLER_LNAME', 'BCD_CALLER_ADDR1', 'BCD_CALLER_ADDR2', 'BCD_CALLER_CITY',
        'BCD_EMAIL', 'English_Read___Speak', 'Hearing_Loss', 'Repeat_on_the_phone',
        'Internet_Service', 'Internet_Provider', 'Home_Landline', 'Cell_Phone___Home_Phone',
        'Cell_Phone', 'Appt_Time', 'Else_Hearing_Loss', 'Service_Type', 'Outcome_Code', 'FileName'
    ]

    html_content = f"""
    <html>
    <head>
        <title>AloricaReconciliation Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #2c3e50; }}
            .table-container {{ overflow-x: auto; margin-bottom: 20px; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            tr.mismatch td {{
                background-color: #f8d7da !important;
                color: #721c24;
            }}
            .hidden {{ display: none; }}
        </style>
        <script>
            function toggleMismatchOnly() {{
                const checkbox = document.getElementById('showMismatchOnly');
                const rows = document.querySelectorAll('#comparisonTable tbody tr');
                rows.forEach(row => {{
                    if (checkbox.checked) {{
                        if (row.classList.contains('match')) {{
                            row.classList.add('hidden');
                        }}
                    }} else {{
                        row.classList.remove('hidden');
                    }}
                }});
            }}
        </script>
    </head>
    <body>
        <h1>AloricaReconciliation Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_result)}</p>
        <p><b>Total Matches:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatches:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <hr>

        <label style="font-weight: bold; font-size: 14px; color: #555;">
            <span style="color: #d35400;">⚠</span> Showing mismatches below
        </label>


        </label>
        <br><br>

        <h2>Detailed Comparison</h2>
        <div class='table-container'>
            <table id="comparisonTable">
                <thead>
                    <tr>
                        <th>Row #</th>
                        {''.join(f'<th>{col}_Source</th><th>{col}_Target</th>' for col in compare_columns)}
                        <th>Status</th>
                        <th>Mismatched Columns</th>
                    </tr>
                </thead>
                <tbody>
    """

    for idx, row in comparison_result[comparison_result["Status"] != "Match"].iterrows():
        row_class = 'match' if row["Status"] == "Match" else 'mismatch'
        html_content += f'<tr class="{row_class}">'
        html_content += f'<td>{idx + 1}</td>'  # Row #
        for col in compare_columns:
            html_content += f'<td>{row.get(f"{col}_Source", "N/A")}</td>'
            html_content += f'<td>{row.get(f"{col}_Target", "N/A")}</td>'
        html_content += f'<td>{row["Status"]}</td>'
        html_content += f'<td>{row["Mismatched_Columns"]}</td>'
        html_content += '</tr>'

    html_content += """
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """

    return html_content

def provoke_salesforce_report(comparison_result, comparison_date, table_name):
    """Generates a dynamic HTML report for any table validation"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_result['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source', 0) + status_counts.get('Missing in Target', 0)

    # Dynamically get compare columns from the merged data (remove _Source/_Target suffixes)
    all_columns = comparison_result.columns
    compare_columns = []
    for col in all_columns:
        if col.endswith('_Source') and not col.startswith('Status') and not col.endswith('_Match') and col != 'Mismatched_Columns':
            base_col = col.replace('_Source', '')
            target_col = f"{base_col}_Target"
            if target_col in all_columns:
                compare_columns.append(base_col)
    compare_columns = list(dict.fromkeys(compare_columns))  # Remove duplicates

    html_content = f"""
    <html>
    <head>
        <title>{table_name} Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #2c3e50; }}
            .table-container {{ overflow-x: auto; margin-bottom: 20px; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            .mismatch {{ background-color: #f8d7da; color: #721c24; }}
            .na {{ color: #7f8c8d; }}
            .hidden {{ display: none; }}
        </style>
        <script>
            function toggleMismatchOnly() {{
                const checkbox = document.getElementById('showMismatchOnly');
                const rows = document.querySelectorAll('#comparisonTable tbody tr');
                rows.forEach(row => {{
                    if (checkbox.checked) {{
                        row.classList.contains('match') ? row.classList.add('hidden') : row.classList.remove('hidden');
                    }} else {{
                        row.classList.remove('hidden');
                    }}
                }});
            }}
        </script>
    </head>
    <body>
        <h1>{table_name} Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <p><b>Date:</b> {comparison_date}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_result)}</p>
        <p><b>Total Matches:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatches:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <hr>

        <label>
            <input type="checkbox" id="showMismatchOnly" onchange="toggleMismatchOnly()"> Show Mismatch Only
        </label>
        <br><br>

        <h2>Detailed Comparison</h2>
        <div class='table-container'>
            <table id="comparisonTable">
                <thead>
                    <tr>
                        <th>Mismatched Columns</th>
                        <th>Id</th>
                        {''.join(f'<th>{col}_Source</th><th>{col}_Target</th>' for col in compare_columns)}
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                {''.join(
        '<tr class="' + ('match' if row["Status"] == "Match" else 'mismatch') + '">' +
        f'<td>{row.get("Mismatched_Columns", "")}</td>' +
        f'<td>{row.get("Id_Source", row.get("Id_Target", "N/A"))}</td>' +
        ''.join(
            f'<td>{row.get(f"{col}_Source", "N/A")}</td>' +
            f'<td>{row.get(f"{col}_Target", "N/A")}</td>'
            for col in compare_columns
        ) +
        f'<td class="{("match" if row["Status"] == "Match" else "mismatch" if row["Status"] in ["Data Mismatch", "Missing in Source", "Missing in Target"] else "")}">{row.get("Status", "Unknown")}</td>' +
        '</tr>'
        for _, row in comparison_result.iterrows()
    )}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """
    return html_content

def generate_sf_chatter_activity_report(comparison_result):
    """Generates HTML report for SF_ChatterActivity validation"""

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status_counts = comparison_result['Status'].value_counts().to_dict()
    total_matches = status_counts.get('Match', 0)
    total_mismatches = status_counts.get('Data Mismatch', 0) + status_counts.get('Missing in Source',
                                                                                 0) + status_counts.get(
        'Missing in Target', 0)

    compare_columns = ['Id', 'CommentCount', 'InfluenceRawRank', 'LikeReceivedCount',
                                                     'ParentId', 'PostCount']

    html_content = f"""
    <html>
    <head>
        <title>SF_ChatterActivity Validation Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #2c3e50; }}
            .table-container {{ overflow-x: auto; margin-bottom: 20px; }}
            table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #3498db; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            .match {{ background-color: #d4edda; color: #155724; }}
            tr.mismatch td {{
                background-color: #f8d7da !important;
                color: #721c24;
            }}

            .na {{ color: #7f8c8d; }}
            .hidden {{ display: none; }}
        </style>
        <script>
            // Suppress IDE warning: Unresolved reference 'document'
            function toggleMismatchOnly() {{
                const checkbox = document.getElementById('showMismatchOnly');
                const rows = document.querySelectorAll('#comparisonTable tbody tr');
                rows.forEach(row => {{
                    if (checkbox.checked) {{
                        row.classList.contains('match') ? row.classList.add('hidden') : row.classList.remove('hidden');
                    }} else {{
                        row.classList.remove('hidden');
                    }}
                }});
            }}
        </script>
    </head>
    <body>
        <h1>SF_ChatterActivity Validation Report</h1>
        <p><b>Generated On:</b> {timestamp}</p>
        <h2>Summary</h2>
        <p><b>Total Records:</b> {len(comparison_result)}</p>
        <p><b>Total Matches:</b> <span class='match'>{total_matches}</span></p>
        <p><b>Total Mismatches:</b> <span class='mismatch'>{total_mismatches}</span></p>
        <hr>

        <label>
            <input type="checkbox" id="showMismatchOnly" onchange="toggleMismatchOnly()"> Show Mismatch Only
        </label>
        <br><br>

        <h2>Detailed Comparison</h2>
        <div class='table-container'>
            <table id="comparisonTable">
                <thead>
                    <tr>
                        <th>Id</th>
                        {''.join(f'<th>{col}_Source</th><th>{col}_Target</th>' for col in compare_columns)}
                        <th>Status</th>
                        <th>Mismatched Columns</th>
                    </tr>
                </thead>
                <tbody>
                {''.join(
        '<tr class="' + ('match' if row["Status"] == "Match" else 'mismatch') + '">' +
        f'<td>{row["Id_Source"] if pd.notna(row["Id_Source"]) else row["Id_Target"] or "N/A"}</td>' +
        ''.join(
            ''.join(
            f'<td>{row.get(f"{col}_Source", "N/A") if pd.notna(row.get(f"{col}_Source", None)) else "N/A"}</td>' +
            f'<td>{row.get(f"{col}_Target", "N/A") if pd.notna(row.get(f"{col}_Target", None)) else "N/A"}</td>'
            for col in compare_columns
        )

        ) +
        f'<td class="{("match" if row["Status"] == "Match" else "mismatch" if row["Status"] in ["Data Mismatch", "Missing in Source", "Missing in Target"] else "")}">{row["Status"]}</td>' +
        f'<td>{row["Mismatched_Columns"]}</td>' +
        '</tr>'
        for _, row in comparison_result.iterrows()
    )}
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """
    return html_content

def get_safe_filename(source_table):
    # Remove characters like [], dots, spaces, replace with underscore
    safe_name = re.sub(r'[^\w]', '_', source_table)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"comparison_report_{safe_name}_{timestamp}.html"

def generate_datewise_count_report_html(comparison_df, source_table, target_table):

    # Calculate summary stats
    total_source = comparison_df['Count_source'].sum()
    total_target = comparison_df['Count_target'].sum()
    diff = abs(total_source - total_target)
    status = "Match" if diff == 0 else "Mismatch"

    generated_on = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Style for the table
    style = """
    <style>
        table { border-collapse: collapse; width: 80%; }
        th, td { border: 1px solid #999; padding: 8px; text-align: left; }
        th { background-color: #4a90e2; color: white; }
        .altrow { background-color: #f2f2f2; }
        .match { background-color: #d8f3d8; }
        .mismatch { background-color: #f3d8d8; }
        .mismatch-yes { background-color: #ffcdd2; }   /* light red */
        .mismatch-no { background-color: #c8e6c9; }    /* light green */
    </style>
    """

    # Generate rows for the summary table
    summary_html = f"""
    <table>
      <tr><th>Source Table</th><td>{source_table}</td></tr>
      <tr><th>Target Table</th><td>{target_table}</td></tr>
      <tr><th>Source Count</th><td>{total_source}</td></tr>
      <tr><th>Target Count</th><td>{total_target}</td></tr>
      <tr><th>Difference</th><td>{diff}</td></tr>
      <tr class="{'match' if status == 'Match' else 'mismatch'}"><th>Status</th><td>{status}</td></tr>
    </table>
    """

    # Build datewise table html with colored mismatch cells
    datewise_html = '<table><thead><tr><th>Date</th><th>Source Count</th><th>Target Count</th><th>Mismatch</th></tr></thead><tbody>'
    for i, row in comparison_df.iterrows():
        cls = "altrow" if i % 2 else ""
        mismatch_text = "Yes" if row['Mismatch'] else "No"
        mismatch_cell_class = "mismatch-yes" if mismatch_text == "Yes" else "mismatch-no"
        datewise_html += f'''
        <tr class="{cls}">
            <td>{row["Date"].strftime("%Y-%m-%d")}</td>
            <td>{int(row["Count_source"])}</td>
            <td>{int(row["Count_target"])}</td>
            <td class="{mismatch_cell_class}">{mismatch_text}</td>
        </tr>
        '''
    datewise_html += '</tbody></table>'

    html = f"""
    <html>
    <head>
        <title>Count Validation Report</title>
        {style}
    </head>
    <body>
        <h1>Count Validation Report</h1>
        <p><b>Generated On:</b> {generated_on}</p>
        <h2>Count Comparison Summary</h2>
        {summary_html}
        <h2>Datewise Count Comparison</h2>
        {datewise_html}
    </body>
    </html>
    """
    return html

def save_billing_disposition_html_report(html_or_tuple):
    """
    Save HTML + CSV report for billing disposition.
    Works with either:
    - html_or_tuple = HTML string
    - html_or_tuple = tuple (html_content, csv_path)
    """
    import os, datetime, inspect

    # Extract context and result_df if available
    context = None
    frame = inspect.currentframe()
    while frame:
        maybe_context = frame.f_locals.get('context')
        if maybe_context:
            context = maybe_context
            break
        frame = frame.f_back

    # Determine HTML content and CSV path
    if isinstance(html_or_tuple, tuple):
        html_content, csv_generated_path = html_or_tuple
    else:
        html_content = html_or_tuple
        csv_generated_path = None

    # Extract context info
    start_date = getattr(context, 'start_date', 'unknown_start')
    end_date = getattr(context, 'end_date', 'unknown_end')
    disposition_name = getattr(context, 'disposition_name', 'unknown_disposition')

    def clean(value):
        return re.sub(r'_+', '_', re.sub(r'[^\w]', '_', str(value))).strip('_') if value else ''

    safe_start = clean(start_date)
    safe_end = clean(end_date)
    safe_disposition = clean(disposition_name)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Subfolder path
    subfolder_name = f"{timestamp}_{safe_disposition}_{safe_start}_to_{safe_end}"
    subfolder_path = os.path.join(reports_path, subfolder_name)
    os.makedirs(subfolder_path, exist_ok=True)

    html_path = os.path.join(subfolder_path, "comparison_report.html")
    csv_path = os.path.join(subfolder_path, "comparison.csv")

    # Move CSV if it exists
    if csv_generated_path and os.path.exists(csv_generated_path):
        os.replace(csv_generated_path, csv_path)
        print(f"✅ CSV saved to: {csv_path}")

    # Save HTML
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"✅ HTML report saved to: {html_path}")