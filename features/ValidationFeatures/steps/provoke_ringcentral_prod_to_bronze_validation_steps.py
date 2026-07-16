from behave import when, then
from utils.utils import *
from html_report_generator import *

@when('I fetch ringcentral full data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source_table values and their corresponding functions
    source_table_function_map = {
        "[ADF].[Staging].[RingCentral_AbandonSkill]": fetch_RingCentral_AbandonSkill_data,
        "[ADF].[Staging].[RingCentral_AgentSkills]": fetch_RingCentral_AgentSkills_data,
        "[ADF].[Staging].[RingCentral_Agents]": fetch_RingCentral_Agents_data,
        "[ADF].[Staging].[RingCentral_AgentStateLog]": fetch_RingCentral_AgentStateLog_data,
        "[ADF].[Staging].[RingCentral_AgentSummary]": fetch_RingCentral_AgentSummary_data,
        "[ADF].[Staging].[RingCentral_AgentTimeTTS]": fetch_RingCentral_AgentTimeTTS_data,
        "[ADF].[Staging].[RingCentral_AgentTimecard]": fetch_RingCentral_AgentTimecard_data,
        "[ADF].[Staging].[RingCentral_AgentTime]": fetch_RingCentral_AgentTime_data,
        "[ADF].[Staging].[RingCentral_AllAttempts]": fetch_RingCentral_AllAttempts_data,
        "[ADF].[Staging].[RingCentral_CDR]": fetch_RingCentral_CDR_data,
        "[ADF].[Staging].[RingCentral_CallDetail]": fetch_RingCentral_CallDetail_data,
        "[ADF].[Staging].[RingCentral_CallDetailHistory]": fetch_RingCentral_CallDetailHistory_data,
        "[ADF].[Staging].[RingCentral_CallDetail_2]": fetch_RingCentral_CallDetail_2_data,
        "[ADF].[Staging].[RingCentral_CallDetail_2_History]": fetch_RingCentral_CallDetail_2_History_data,
        "[ADF].[Staging].[RingCentral_Campaigns]": fetch_RingCentral_Campaigns_data,
        "[ADF].[Staging].[RingCentral_ContactEndReason]": fetch_RingCentral_ContactEndReason_data,
        "[ADF].[Staging].[RingCentral_ContactTime]": fetch_RingCentral_ContactTime_data,
        "[ADF].[Staging].[RingCentral_ContactTimeTTS]": fetch_RingCentral_ContactTimeTTS_data,
        "[ADF].[Staging].[RingCentral_ExpandedCallDetail]": fetch_RingCentral_ExpandedCallDetail_data,
        "[ADF].[Staging].[RingCentral_ListInventorybyModified]": fetch_RingCentral_ListInventorybyModified_data,
        "[ADF].[Staging].[RingCentral_Media]": fetch_RingCentral_Media_data,
        "[ADF].[Staging].[RingCentral_SkillDetail]": fetch_RingCentral_SkillDetail_data,
        "[ADF].[Staging].[RingCentral_Skills]": fetch_RingCentral_Skills_data,
        "[ADF].[Staging].[RingCentral_State]": fetch_RingCentral_State_data,
        "[ADF].[Staging].[RingCentral_Teams]": fetch_RingCentral_Teams_data,
    }

    target_table_function_map = {
        "Bronze.[ringcentral].[RingCentral_AbandonSkill]": fetch_RingCentral_AbandonSkill_data,
        "Bronze.[ringcentral].[RingCentral_AgentSkills]": fetch_RingCentral_AgentSkills_data,
        "Bronze.[ringcentral].[RingCentral_Agents]": fetch_RingCentral_Agents_data,
        "Bronze.[ringcentral].[RingCentral_AgentStateLog]": fetch_RingCentral_AgentStateLog_data,
        "Bronze.[ringcentral].[RingCentral_AgentSummary]": fetch_RingCentral_AgentSummary_data,
        "Bronze.[ringcentral].[RingCentral_AgentTimeTTS]": fetch_RingCentral_AgentTimeTTS_data,
        "Bronze.[ringcentral].[RingCentral_AgentTimecard]": fetch_RingCentral_AgentTimecard_data,
        "Bronze.[ringcentral].[RingCentral_AllAttempts]": fetch_RingCentral_AllAttempts_data,
        "Bronze.[ringcentral].[RingCentral_CDR]": fetch_RingCentral_CDR_data,
        "Bronze.[ringcentral].[RingCentral_AgentTime]": fetch_RingCentral_AgentTime_data,
        "Bronze.[ringcentral].[RingCentral_CallDetail]": fetch_RingCentral_CallDetail_data,
        "Bronze.[ringcentral].[RingCentral_CallDetailHistory]": fetch_RingCentral_CallDetailHistory_data,
        "Bronze.[ringcentral].[RingCentral_CallDetail_2]": fetch_RingCentral_CallDetail_2_data,
        "Bronze.[ringcentral].[RingCentral_CallDetail_2_History]": fetch_RingCentral_CallDetail_2_History_data,
        "Bronze.[ringcentral].[RingCentral_Campaigns]": fetch_RingCentral_Campaigns_data,
        "Bronze.[ringcentral].[RingCentral_ContactEndReason]": fetch_RingCentral_ContactEndReason_data,
        "Bronze.[ringcentral].[RingCentral_ContactTime]": fetch_RingCentral_ContactTime_data,
        "Bronze.[ringcentral].[RingCentral_ContactTimeTTS]": fetch_RingCentral_ContactTimeTTS_data,
        "Bronze.[ringcentral].[RingCentral_ExpandedCallDetail]": fetch_RingCentral_ExpandedCallDetail_data,
        "Bronze.[ringcentral].[RingCentral_ListInventorybyModified]": fetch_RingCentral_ListInventorybyModified_data,
        "Bronze.[ringcentral].[RingCentral_Media]": fetch_RingCentral_Media_data,
        "Bronze.[ringcentral].[RingCentral_SkillDetail]": fetch_RingCentral_SkillDetail_data,
        "Bronze.[ringcentral].[RingCentral_Skills]": fetch_RingCentral_Skills_data,
        "Bronze.[ringcentral].[RingCentral_State]": fetch_RingCentral_State_data,
        "Bronze.[ringcentral].[RingCentral_Teams]": fetch_RingCentral_Teams_data,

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

@then('the ring central table full data should match')
def step_compare_data(context):
    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame)
    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)