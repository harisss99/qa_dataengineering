Feature: Provoke Salesforce Bronze Count Feature


  Scenario: Verify Connection is established and high level count comparison for Salesforce Account History table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_AccountHistory]" and "Bronze.[salesforce].[AccountHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Addresses__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Addresses__c]" and "Bronze.[salesforce].[Addresses__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce AssetHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_AssetHistory]" and "Bronze.[salesforce].[AssetHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Audit_Log__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Audit_Log__c]" and "Bronze.[salesforce].[Audit_Log__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce CCWS_Asset_History__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]" and "Bronze.[salesforce].[CCWS_Asset_History__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce CCWS_Asset__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_CCWS_Asset__c]" and "Bronze.[salesforce].[CCWS_Asset__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce CampaignHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_CampaignHistory]" and "Bronze.[salesforce].[CampaignHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Account table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Account]" and "Bronze.[salesforce].[Account]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce CampaignMember table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_CampaignMember]" and "Bronze.[salesforce].[CampaignMember]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce ChatterActivity table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_ChatterActivity]" and "Bronze.[salesforce].[ChatterActivity]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce ContactHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_ContactHistory]" and "Bronze.[salesforce].[ContactHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Cutomer_Document__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Cutomer_Document__c]" and "Bronze.[salesforce].[Cutomer_Document__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Dialer__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Dialer__c]" and "Bronze.[salesforce].[Dialer__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Evaluation__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Evaluation__c]" and "Bronze.[salesforce].[Evaluation__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Event table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Event]" and "Bronze.[salesforce].[Event]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce LeadHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_LeadHistory]" and "Bronze.[salesforce].[LeadHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Cutomer_Document__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Note]" and "Bronze.[salesforce].[Note]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Opportunity table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Opportunity]" and "Bronze.[salesforce].[Opportunity]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce OpportunityContactRole table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_OpportunityContactRole]" and "Bronze.[salesforce].[OpportunityContactRole]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce OrderHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_OrderHistory]" and "Bronze.[salesforce].[OrderHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce OrderItemHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_OrderItemHistory]" and "Bronze.[salesforce].[OrderItemHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce RecordType table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_RecordType]" and "Bronze.[salesforce].[RecordType]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Survey_Responce__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Survey_Responce__c]" and "Bronze.[salesforce].[Survey_Responce__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce TransUnion_Response__c table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_TransUnion_Response__c]" and "Bronze.[salesforce].[TransUnion_Response__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce User table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_User]" and "Bronze.[salesforce].[User]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce WorkOrderHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_WorkOrderHistory]" and "Bronze.[salesforce].[WorkOrderHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce WorkOrderLineItem table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_WorkOrderLineItem]" and "Bronze.[salesforce].[WorkOrderLineItem]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce CaseHistory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_CaseHistory]" and "Bronze.[salesforce].[CaseHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Task table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Task]" and "Bronze.[salesforce].[Task]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce Case table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Case]" and "Bronze.[salesforce].[Case]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Salesforce OrderItem table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_OrderItem]" and "Bronze.[salesforce].[OrderItem]"
    Then A report is generated for the overall count comparison between two tables

    ##date level
  Scenario: Verify Connection is established and date level count comparison for Salesforce Account History table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_AccountHistory]" and "Bronze.[salesforce].[AccountHistory]" with respect to "AccountHistoryCount"
    Then the data should match for column "AccountHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Addresses__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Addresses__c]" and "Bronze.[salesforce].[Addresses__c]" with respect to "AddressesCount"
    Then the data should match for column "AddressesCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce AssetHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_AssetHistory]" and "Bronze.[salesforce].[AssetHistory]" with respect to "AssetHistoryCount"
    Then the data should match for column "AssetHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Audit_Log__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Audit_Log__c]" and "Bronze.[salesforce].[Audit_Log__c]" with respect to "Audit_LogCount"
    Then the data should match for column "Audit_LogCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce CCWS_Asset_History__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]" and "Bronze.[salesforce].[CCWS_Asset_History__c]" with respect to "CCWS_Asset_HistoryCount"
    Then the data should match for column "CCWS_Asset_HistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce CCWS_Asset__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_CCWS_Asset__c]" and "Bronze.[salesforce].[CCWS_Asset__c]" with respect to "CCWS_AssetCount"
    Then the data should match for column "CCWS_AssetCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce CampaignHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_CampaignHistory]" and "Bronze.[salesforce].[CampaignHistory]" with respect to "CampaignHistoryCount"
    Then the data should match for column "CampaignHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Account table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Account]" and "Bronze.[salesforce].[Account]" with respect to "AccountCount"
    Then the data should match for column "AccountCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce CampaignMember table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_CampaignMember]" and "Bronze.[salesforce].[CampaignMember]" with respect to "CampaignMemberCount"
    Then the data should match for column "CampaignMemberCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce ChatterActivity table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_ChatterActivity]" and "Bronze.[salesforce].[ChatterActivity]" with respect to "ChatterActivityCount"
    Then the data should match for column "ChatterActivityCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce ContactHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_ContactHistory]" and "Bronze.[salesforce].[ContactHistory]" with respect to "ContactHistoryCount"
    Then the data should match for column "ContactHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Cutomer_Document__c table (1st instance)
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Cutomer_Document__c]" and "Bronze.[salesforce].[Cutomer_Document__c]" with respect to "Cutomer_DocumentCount"
    Then the data should match for column "Cutomer_DocumentCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Dialer__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Dialer__c]" and "Bronze.[salesforce].[Dialer__c]" with respect to "DialerCount"
    Then the data should match for column "DialerCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Evaluation__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Evaluation__c]" and "Bronze.[salesforce].[Evaluation__c]" with respect to "EvaluationCount"
    Then the data should match for column "EvaluationCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Event table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Event]" and "Bronze.[salesforce].[Event]" with respect to "EventCount"
    Then the data should match for column "EventCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce LeadHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_LeadHistory]" and "Bronze.[salesforce].[LeadHistory]" with respect to "LeadHistoryCount"
    Then the data should match for column "LeadHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Lead table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Lead]" and "Bronze.[salesforce].[Lead]" with respect to "LeadCount"
    Then the data should match for column "LeadHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Cutomer_Document__c table (2nd instance)
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Note]" and "Bronze.[salesforce].[Note]" with respect to "NoteCount"
    Then the data should match for column "NoteCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Opportunity table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Opportunity]" and "Bronze.[salesforce].[Opportunity]" with respect to "OpportunityCount"
    Then the data should match for column "OpportunityCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce OpportunityContactRole table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_OpportunityContactRole]" and "Bronze.[salesforce].[OpportunityContactRole]" with respect to "OpportunityContactRoleCount"
    Then the data should match for column "OpportunityContactRoleCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce OrderHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_OrderHistory]" and "Bronze.[salesforce].[OrderHistory]" with respect to "OrderHistoryCount"
    Then the data should match for column "OrderHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce OrderItemHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_OrderItemHistory]" and "Bronze.[salesforce].[OrderItemHistory]" with respect to "OrderItemHistoryCount"
    Then the data should match for column "OrderItemHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce RecordType table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_RecordType]" and "Bronze.[salesforce].[RecordType]" with respect to "RecordTypeCount"
    Then the data should match for column "RecordTypeCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Survey_Responce__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Survey_Responce__c]" and "Bronze.[salesforce].[Survey_Responce__c]" with respect to "Survey_ResponceCount"
    Then the data should match for column "Survey_ResponceCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce TransUnion_Response__c table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_TransUnion_Response__c]" and "Bronze.[salesforce].[TransUnion_Response__c]" with respect to "TransUnion_ResponseCount"
    Then the data should match for column "TransUnion_ResponseCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce User table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_User]" and "Bronze.[salesforce].[User]" with respect to "UserCount"
    Then the data should match for column "UserCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce WorkOrderHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_WorkOrderHistory]" and "Bronze.[salesforce].[WorkOrderHistory]" with respect to "WorkOrderHistoryCount"
    Then the data should match for column "WorkOrderHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce WorkOrderLineItem table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_WorkOrderLineItem]" and "Bronze.[salesforce].[WorkOrderLineItem]" with respect to "WorkOrderLineItemCount"
    Then the data should match for column "WorkOrderLineItemCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce CaseHistory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_CaseHistory]" and "Bronze.[salesforce].[CaseHistory]" with respect to "CaseHistoryCount"
    Then the data should match for column "CaseHistoryCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Task table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Task]" and "Bronze.[salesforce].[Task]" with respect to "TaskCount"
    Then the data should match for column "TaskCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce Case table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_Case]" and "Bronze.[salesforce].[Case]" with respect to "CaseCount"
    Then the data should match for column "CaseCount"

  Scenario: Verify Connection is established and date level count comparison for Salesforce OrderItem table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I fetch data from "[SalesForce].[dbo].[SF_OrderItem]" and "Bronze.[salesforce].[OrderItem]" with respect to "OrderItemCount"
    Then the data should match for column "OrderItemCount"