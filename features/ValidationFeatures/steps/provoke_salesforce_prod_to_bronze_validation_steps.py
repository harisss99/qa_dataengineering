from behave import given, when, then
from utils.utils import *
import datetime, time


@when('I fetch provoke salesforce data for {days_back:d} days back from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, days_back, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Calculate comparison_date as date-only
    comparison_date = (datetime.datetime.now() - datetime.timedelta(days=days_back)).date()

    # Store date-only for report filtering
    context.comparison_date = comparison_date
    context.table_name = source_table.split('.')[-1].strip('[]')  # Extract table name (e.g., SF_CaseHistory)

    # Define mapping for source and target tables
    source_table_function_map = {
        "[SalesForce].[dbo].[SF_CaseHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_casehistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_AccountHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_accounthistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_AssetHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_assethistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_ContactHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_contacthistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Dialer__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_dialer_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_LeadHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_leadhistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Note]": lambda conn, cursor, table: fetch_provoke_bronze_sf_note_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_OpportunityContactRole]": lambda conn, cursor, table: fetch_provoke_bronze_sf_opportunitycontactrole_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_OrderHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_orderhistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_RecordType]": lambda conn, cursor, table: fetch_provoke_bronze_sf_recordtype_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_OrderItemHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_orderitemhistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Survey_Response__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_survey_response_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_TransUnion_Response__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_transunion_response_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_WorkOrderHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_workorderhistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_WorkOrderLineItem]": lambda conn, cursor, table: fetch_provoke_bronze_sf_workorderlineitem_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Addresses__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_addresses_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Audit_Log__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_audit_log_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_ccws_asset_history_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_CCWS_Asset__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_ccws_asset_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_CampaignHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_campaignhistory_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_CampaignMember]": lambda conn, cursor, table: fetch_provoke_bronze_sf_campaignmember_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Event]": lambda conn, cursor, table: fetch_provoke_bronze_sf_event_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_User]": lambda conn, cursor, table: fetch_provoke_bronze_sf_user_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Account]": lambda conn, cursor, table: fetch_provoke_bronze_sf_account_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Customer_Document__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_customer_document_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Evaluation__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_evaluation_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Opportunity]": lambda conn, cursor, table: fetch_provoke_bronze_sf_opportunity_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Task]": lambda conn, cursor, table: fetch_provoke_bronze_sf_task_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_Case]": lambda conn, cursor, table: fetch_provoke_bronze_sf_case_data_source(conn, cursor, table, str(comparison_date)),
        "[SalesForce].[dbo].[SF_OrderItem]": lambda conn, cursor, table: fetch_provoke_bronze_sf_orderitem_data_source(conn, cursor, table, str(comparison_date))
    }

    target_table_function_map = {
        "[salesforce].[CaseHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_casehistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[AccountHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_accounthistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[AssetHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_assethistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[ContactHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_contacthistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Dialer__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_dialer_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[LeadHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_leadhistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Note]": lambda conn, cursor, table: fetch_provoke_bronze_sf_note_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[OpportunityContactRole]": lambda conn, cursor, table: fetch_provoke_bronze_sf_opportunitycontactrole_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[OrderHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_orderhistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[RecordType]": lambda conn, cursor, table: fetch_provoke_bronze_sf_recordtype_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[OrderItemHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_orderitemhistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Survey_Response__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_survey_response_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[TransUnion_Response__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_transunion_response_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[WorkOrderHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_workorderhistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[WorkOrderLineItem]": lambda conn, cursor, table: fetch_provoke_bronze_sf_workorderlineitem_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Addresses__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_addresses_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Audit_Log__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_audit_log_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[CCWS_Asset_History__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_ccws_asset_history_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[CCWS_Asset__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_ccws_asset_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[CampaignHistory]": lambda conn, cursor, table: fetch_provoke_bronze_sf_campaignhistory_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[CampaignMember]": lambda conn, cursor, table: fetch_provoke_bronze_sf_campaignmember_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Event]": lambda conn, cursor, table: fetch_provoke_bronze_sf_event_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[User]": lambda conn, cursor, table: fetch_provoke_bronze_sf_user_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Account]": lambda conn, cursor, table: fetch_provoke_bronze_sf_account_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Customer_Document__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_customer_document_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Evaluation__c]": lambda conn, cursor, table: fetch_provoke_bronze_sf_evaluation_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Opportunity]": lambda conn, cursor, table: fetch_provoke_bronze_sf_opportunity_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Task]": lambda conn, cursor, table: fetch_provoke_bronze_sf_task_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[Case]": lambda conn, cursor, table: fetch_provoke_bronze_sf_case_data_target(conn, cursor, table, str(comparison_date)),
        "[salesforce].[OrderItem]": lambda conn, cursor, table: fetch_provoke_bronze_sf_orderitem_data_target(conn, cursor, table, str(comparison_date))
    }

    # Fetch data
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


@when('I fetch provoke salesforce data from "{source_table}" and "{target_table}"')
def step_compare_full_data_no_days(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Set table name for report
    context.table_name = source_table.split('.')[-1].strip('[]')  # Extract table name (e.g., SF_ChatterActivity)

    # Define mapping for source and target tables
    source_table_function_map = {
        "[SalesForce].[dbo].[SF_ChatterActivity]": fetch_provoke_bronze_sf_chatteractivity_data_source
    }

    target_table_function_map = {
        "Bronze.[salesforce].[ChatterActivity]": fetch_provoke_bronze_sf_chatteractivity_data_target
    }

    # Fetch data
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