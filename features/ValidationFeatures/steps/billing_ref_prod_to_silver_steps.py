from behave import given, when, then
from utils.utils import *
from html_report_generator import *

@when('I fetch ref full data from "{source_table}" and "{target_table}"')
def step_compare_full_data(context, source_table, target_table):
    conn_source = context.conn_source
    cursor_source = context.cursor_source
    conn_target = context.conn_target
    cursor_target = context.cursor_target

    # Define a mapping between source_table values and their corresponding functions
    source_table_function_map = {
        "[BI_OLAP].[dbo].[Ref_AreaCode]": fetch_refAreaCode_data,
        "[BI_OLAP].[dbo].[Ref_CountryCode]": fetch_refCountryCode_data,
        "[BI_OLAP].[dbo].[Ref_EmailGroup]": fetch_refEmailGroup_data,
        "[BI_OLAP].[dbo].[Ref_EmployeePhoneNumber]": fetch_refEmployeePhoneNumber_data,
        "[BI_OLAP].[dbo].[Ref_ExternalIPAddress]": fetch_refExternalIPAddress_data,
        "[BI_OLAP].[dbo].[Ref_InternalUserFilter]": fetch_refInternalUserFilter_data,
        "[BI_OLAP].[dbo].[Ref_InternationalCallCodes]": fetch_refInternationalCallCodes_data,
        "[BI_OLAP].[dbo].[Ref_InternationalTollFree]": fetch_refInternationalTollFree_data,
        "[BI_OLAP].[dbo].[Ref_InternalIPAddress]": fetch_refInternalIPAddress_data,
        "[BI_OLAP].[dbo].[Ref_NumberFilter]": fetch_refNumberFilter_data,
        "[BI_OLAP].[dbo].Ref_ReverseFilter": fetch_refReverseFilter_data,
        "[BI_OLAP].[dbo].[Ref_UserFilter]": fetch_refUserFilter_data,
        "[BI_OLAP].[dbo].[Ref_UserInfo]": fetch_refUserInfo_data,
        "[BI_OLAP].[dbo].Ref_EmailAddress": fetch_refEmailAddress_data,
        "[BI_OLAP].[dbo].[Ref_ProblemReport]": fetch_refProblemReport_data
    }

    target_table_function_map = {
        "[Silver].[billing].[ref_areacode]": fetch_refAreaCode_data,
        "[Silver].[billing].[Ref_CountryCode]": fetch_refCountryCode_data,
        "[Silver].[billing].[Ref_EmailGroup]": fetch_refEmailGroup_data,
        "[Silver].[billing].[Ref_EmployeePhoneNumber]": fetch_refEmployeePhoneNumber_data,
        "[Silver].[billing].[Ref_ExternalIPAddress]": fetch_refExternalIPAddress_data,
        "[Silver].[billing].[Ref_InternalUserFilter]": fetch_refInternalUserFilter_data,
        "[Silver].[billing].[ref_internationalcallcodes]": fetch_refInternationalCallCodes_data,
        "[Silver].[billing].[ref_internationaltollfree]": fetch_refInternationalTollFree_data,
        "[Silver].[billing].[Ref_InternalIPAddress]": fetch_refInternalIPAddress_data,
        "[Silver].[billing].[Ref_NumberFilter]": fetch_refNumberFilter_data,
        "[Silver].[billing].Ref_ReverseFilter": fetch_refReverseFilter_data,
        "[Silver].[billing].[Ref_UserFilter]": fetch_refUserFilter_data,
        "[Silver].[billing].[Ref_UserInfo]": fetch_refUserInfo_data,
        "[Silver].[billing].Ref_EmailAddress": fetch_refEmailAddress_data,
        "[Silver].[billing].[Ref_ProblemReport]": fetch_refProblemReport_data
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


@then('the full data should match with key column {key_column}')
def step_compare_ref_area_code_data(context, key_column):
    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame, key_column)
    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)

@then('the ref table full data should match')
def step_compare_data(context):

    comparison_result = compare_dataframes_key_columns(context.source_data_frame, context.target_data_frame )

    html_report = generate_html_report(comparison_result)
    save_html_report(html_report)