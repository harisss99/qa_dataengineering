from behave import given, when, then
from html_report_generator import generate_html_report, save_html_report
from utils.utils import *

@when('I fetch provoke salesforce full data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source_table values and their corresponding functions
    source_table_function_map = {
        "[SalesForce].[dbo].[SF_AssetHistory]": fetch_provoke_sf_assethistory_data,
        "[SalesForce].[dbo].[SF_Audit_Log__c]": fetch_provoke_sf_auditlog_data,
        "[SalesForce].[dbo].[SF_CaseHistory]": fetch_provoke_sf_casehistory_data,
        "[SalesForce].[dbo].[SF_ContactHistory]": fetch_provoke_sf_contacthistory_data,
        "[SalesForce].[dbo].[SF_Customer_Document__c]": fetch_provoke_sf_customerdocument_data,
        "[SalesForce].[dbo].[SF_Lead]": fetch_provoke_sf_lead_data,
        "[SalesForce].[dbo].[SF_OrderHistory]": fetch_provoke_sf_orderhistory_data,
        "[SalesForce].[dbo].[SF_RecordType]": fetch_provoke_sf_recordtype_data,
        "[SalesForce].[dbo].[SF_Task]": fetch_provoke_sf_task_data,
        "[SalesForce].[dbo].[SF_WorkOrderHistory]": fetch_provoke_sf_workorderhistory_data,
        "[SalesForce].[dbo].[SF_Account]": fetch_provoke_sf_account_data,
        "[SalesForce].[dbo].[SF_AccountHistory]": fetch_provoke_sf_accounthistory_data,
        "[SalesForce].[dbo].[SF_Addresses__c]": fetch_provoke_sf_addresses_data,
        "[SalesForce].[dbo].[SF_CampaignHistory]": fetch_provoke_sf_campaignhistory_data,
        "[SalesForce].[dbo].[SF_CampaignMember]": fetch_provoke_sf_campaignmember_data,
        "[SalesForce].[dbo].[SF_Case]": fetch_provoke_sf_case_data,
        "[SalesForce].[dbo].[SF_CCWS_Asset__c]": fetch_provoke_sf_ccwsasset_data,
        "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]": fetch_provoke_sf_ccwsassethistory_data,
        "[SalesForce].[dbo].[SF_ChatterActivity]": fetch_provoke_sf_chatteractivity_data,
        "[SalesForce].[dbo].[SF_Dialer__c]": fetch_provoke_sf_dialer_data,
        "[SalesForce].[dbo].[SF_Evaluation__c]": fetch_provoke_sf_evaluation_data,
        "[SalesForce].[dbo].[SF_Event]": fetch_provoke_sf_event_data,
        "[SalesForce].[dbo].[SF_LeadHistory]": fetch_provoke_sf_leadhistory_data,
        "[SalesForce].[dbo].[SF_Note]": fetch_provoke_sf_note_data,
        "[SalesForce].[dbo].[SF_Opportunity]": fetch_provoke_sf_opportunity_data,
        "[SalesForce].[dbo].[SF_OpportunityContactRole]": fetch_provoke_sf_opportunitycontactrole_data,
        "[SalesForce].[dbo].[SF_OrderItemHistory]": fetch_provoke_sf_orderitemhistory_data,
        "[SalesForce].[dbo].[SF_Survey_Response__c]": fetch_provoke_sf_surveyresponse_data,
        "[SalesForce].[dbo].[SF_User]": fetch_provoke_sf_user_data,
        "[SalesForce].[dbo].[SF_WorkOrderLineItem]": fetch_provoke_sf_workorderlineitem_data,
        "[SalesForce].[dbo].[SF_WorkOrder]": fetch_provoke_sf_workorder_data,
        "[SalesForce].[dbo].[SF_Contact]": fetch_provoke_sf_contact_data,
        "[SalesForce].[dbo].[SF_Asset]": fetch_provoke_sf_asset_data,
        "[SalesForce].[dbo].[SF_Campaign]": fetch_provoke_sf_campaign_data,
        "[SalesForce].[dbo].[SF_Order]": fetch_provoke_sf_order_data,
        "[SalesForce].[dbo].[SF_OrderItem]": fetch_provoke_sf_orderitem_data,
        "[SalesForce].[dbo].[SF_Product2]": fetch_provoke_sf_product2_data
    }

    target_table_function_map = {
        "[Silver].[salesforce].[assethistory]": fetch_provoke_sf_assethistory_data,
        "[Silver].[salesforce].[audit_log__c]": fetch_provoke_sf_auditlog_data,
        "[Silver].[salesforce].[casehistory]": fetch_provoke_sf_casehistory_data,
        "[Silver].[salesforce].[contacthistory]": fetch_provoke_sf_contacthistory_data,
        "[Silver].[salesforce].[customer_document__c]": fetch_provoke_sf_customerdocument_data,
        "[Silver].[salesforce].[lead]": fetch_provoke_sf_lead_data,
        "[Silver].[salesforce].[orderhistory]": fetch_provoke_sf_orderhistory_data,
        "[Silver].[salesforce].[recordtype]": fetch_provoke_sf_recordtype_data,
        "[Silver].[salesforce].[task]": fetch_provoke_sf_task_data,
        "[Silver].[salesforce].[workorderhistory]": fetch_provoke_sf_workorderhistory_data,
        "[Silver].[salesforce].[account]": fetch_provoke_sf_account_data,
        "[Silver].[salesforce].[accounthistory]": fetch_provoke_sf_accounthistory_data,
        "[Silver].[salesforce].[addresses__c]": fetch_provoke_sf_addresses_data,
        "[Silver].[salesforce].[campaignhistory]": fetch_provoke_sf_campaignhistory_data,
        "[Silver].[salesforce].[campaignmember]": fetch_provoke_sf_campaignmember_data,
        "[Silver].[salesforce].[case]": fetch_provoke_sf_case_data,
        "[Silver].[salesforce].[ccws_asset__c]": fetch_provoke_sf_ccwsasset_data,
        "[Silver].[salesforce].[ccws_asset_history__c]": fetch_provoke_sf_ccwsassethistory_data,
        "[Silver].[salesforce].[chatteractivity]": fetch_provoke_sf_chatteractivity_data,
        "[Silver].[salesforce].[dialer__c]": fetch_provoke_sf_dialer_data,
        "[Silver].[salesforce].[evaluation__c]": fetch_provoke_sf_evaluation_data,
        "[Silver].[salesforce].[event]": fetch_provoke_sf_event_data,
        "[Silver].[salesforce].[leadhistory]": fetch_provoke_sf_leadhistory_data,
        "[Silver].[salesforce].[note]": fetch_provoke_sf_note_data,
        "[Silver].[salesforce].[opportunity]": fetch_provoke_sf_opportunity_data,
        "[Silver].[salesforce].[opportunitycontactrole]": fetch_provoke_sf_opportunitycontactrole_data,
        "[Silver].[salesforce].[orderitemhistory]": fetch_provoke_sf_orderitemhistory_data,
        "[Silver].[salesforce].[survey_response__c]": fetch_provoke_sf_surveyresponse_data,
        "[Silver].[salesforce].[user]": fetch_provoke_sf_user_data,
        "[Silver].[salesforce].[workorderlineitem]": fetch_provoke_sf_workorderlineitem_data,
        "[Silver].[salesforce].[workorder]": fetch_provoke_sf_workorder_data,
        "[Silver].[salesforce].[contact]": fetch_provoke_sf_contact_data,
        "[Silver].[salesforce].[asset]": fetch_provoke_sf_asset_data,
        "[Silver].[salesforce].[campaign]": fetch_provoke_sf_campaign_data,
        "[Silver].[salesforce].[order]": fetch_provoke_sf_order_data,
        "[Silver].[salesforce].[orderitem]": fetch_provoke_sf_orderitem_data,
        "[Silver].[salesforce].[product2]": fetch_provoke_sf_product2_data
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

@then('the provoke salesforce table full data should match')
def step_compare_data(context):

    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame )

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@then('the provoke salesforce table full data should match with key column {key_column}')
def step_compare_data(context,key_column):

    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame, key_column )

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)
