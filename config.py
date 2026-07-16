import os
from pathlib import Path

project_base_path = Path(__file__).resolve().parent

# file paths relative to the project base path
reports_path = project_base_path / 'reports'
scripts_validation_path = project_base_path/ 'scripts_validation'
scripts_count_compare_path = project_base_path/ 'scripts_count_compare'
config_variables_path = project_base_path / 'config_variables.yml'
template_html_path = project_base_path / 'template.html'
template_rolka_path = project_base_path / 'rolka_response_template.html'
template_IDVstatus_path = project_base_path / 'IDVstatus_template.html'
template_rolka_event_path = project_base_path / 'rolka_event_template.html'
resource_path = Path(r"\\usw2-qsbi1\Flatfiles")