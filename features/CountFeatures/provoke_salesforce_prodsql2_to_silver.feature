Feature: Provoke Salesforce Silver Count Feature
#
#  Scenario: Verify Connection is established and date level count comparison for SF_AssetHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_AssetHistory]" with date column "CreatedDate" and "Silver.[salesforce].[assethistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Audit_Log__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Audit_Log__c]" with date column "CreatedDate" and "Silver.[salesforce].[audit_log__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Case table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Case]" with date column "CreatedDate" and "Silver.[salesforce].[case]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_CaseHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_CaseHistory]" with date column "CreatedDate" and "Silver.[salesforce].[casehistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_ContactHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_ContactHistory]" with date column "CreatedDate" and "Silver.[salesforce].[contacthistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Customer_Document__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Customer_Document__c]" with date column "CreatedDate" and "Silver.[salesforce].[customer_document__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Lead table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Lead]" with date column "CreatedDate" and "Silver.[salesforce].[lead]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_OrderHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_OrderHistory]" with date column "CreatedDate" and "Silver.[salesforce].[orderhistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_RecordType table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_RecordType]" with date column "CreatedDate" and "Silver.[salesforce].[recordtype]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Task table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Task]" with date column "CreatedDate" and "Silver.[salesforce].[task]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_WorkOrderHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_WorkOrderHistory]" with date column "CreatedDate" and "Silver.[salesforce].[workorderhistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Account table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Account]" with date column "CreatedDate" and "Silver.[salesforce].[account]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_AccountHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_AccountHistory]" with date column "CreatedDate" and "Silver.[salesforce].[accounthistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Addresses__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Addresses__c]" with date column "CreatedDate" and "Silver.[salesforce].[addresses__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Campaign table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Campaign]" with date column "CreatedDate" and "Silver.[salesforce].[campaign]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_CampaignHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_CampaignHistory]" with date column "CreatedDate" and "Silver.[salesforce].[campaignhistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_CampaignMember table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_CampaignMember]" with date column "CreatedDate" and "Silver.[salesforce].[campaignmember]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_CCWS_Asset__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_CCWS_Asset__c]" with date column "CreatedDate" and "Silver.[salesforce].[ccws_asset__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_CCWS_Asset_History__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]" with date column "CreatedDate" and "Silver.[salesforce].[ccws_asset_history__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
  Scenario: Verify Connection is established and high level count comparison for SF_ChatterActivity current table
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_ChatterActivity]" and "Silver.[salesforce].[chatteractivity]"
    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Dialer__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Dialer__c]" with date column "CreatedDate" and "Silver.[salesforce].[dialer__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Evaluation__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Evaluation__c]" with date column "CreatedDate" and "Silver.[salesforce].[evaluation__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Event table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Event]" with date column "CreatedDate" and "Silver.[salesforce].[event]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_LeadHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_LeadHistory]" with date column "CreatedDate" and "Silver.[salesforce].[leadhistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Note table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Note]" with date column "CreatedDate" and "Silver.[salesforce].[note]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Opportunity table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Opportunity]" with date column "CreatedDate" and "Silver.[salesforce].[opportunity]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_OpportunityContactRole table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_OpportunityContactRole]" with date column "CreatedDate" and "Silver.[salesforce].[opportunitycontactrole]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_OrderItemHistory table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_OrderItemHistory]" with date column "CreatedDate" and "Silver.[salesforce].[orderitemhistory]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Survey_Response__c table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Survey_Response__c]" with date column "CreatedDate" and "Silver.[salesforce].[survey_response__c]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_User table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_User]" with date column "CreatedDate" and "Silver.[salesforce].[user]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_WorkOrder table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_WorkOrder]" with date column "CreatedDate" and "Silver.[salesforce].[workorder]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_WorkOrderLineItem table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_WorkOrderLineItem]" with date column "CreatedDate" and "Silver.[salesforce].[workorderlineitem]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Contact table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Contact]" with date column "CreatedDate" and "Silver.[salesforce].[contact]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Asset table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Asset]" with date column "CreatedDate" and "Silver.[salesforce].[asset]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Order table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Order]" with date column "CreatedDate" and "Silver.[salesforce].[order]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_OrderItem table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_OrderItem]" with date column "CreatedDate" and "Silver.[salesforce].[orderitem]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and date level count comparison for SF_Product2 table
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I compare counts between "[SalesForce].[dbo].[SF_Product2]" with date column "CreatedDate" and "Silver.[salesforce].[product2]" with date column "CreatedDate" with PST conversion false
#    Then A report is generated for the count comparison between two tables for each date
