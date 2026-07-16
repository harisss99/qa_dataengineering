Feature: provoke salesforce full data verification prodsql2 to silver
#
#  Scenario: Verify Asset data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_AssetHistory]" and "[Silver].[salesforce].[assethistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify auditlog data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Audit_Log__c]" and "[Silver].[salesforce].[audit_log__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify contacthistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_ContactHistory]" and "[Silver].[salesforce].[contacthistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify casehistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_CaseHistory]" and "[Silver].[salesforce].[casehistory]"
#    Then the provoke salesforce table full data should match
#
#  Scenario: Verify customerdocument data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Customer_Document__c]" and "[Silver].[salesforce].[customer_document__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify lead data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Lead]" and "[Silver].[salesforce].[lead]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify orderhistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_OrderHistory]" and "[Silver].[salesforce].[orderhistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify recordtype data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_RecordType]" and "[Silver].[salesforce].[recordtype]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify task data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Task]" and "[Silver].[salesforce].[task]"
#    Then the provoke salesforce table full data should match with key column Id
##
#  Scenario: Verify workorderhistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_WorkOrderHistory]" and "[Silver].[salesforce].[workorderhistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify account data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Account]" and "[Silver].[salesforce].[account]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify accounthistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_AccountHistory]" and "[Silver].[salesforce].[accounthistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify addresses data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Addresses__c]" and "[Silver].[salesforce].[addresses__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify campaignhistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_CampaignHistory]" and "[Silver].[salesforce].[campaignhistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify campaignmember data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_CampaignMember]" and "[Silver].[salesforce].[campaignmember]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify case data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Case]" and "[Silver].[salesforce].[case]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify ccwsasset data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_CCWS_Asset__c]" and "[Silver].[salesforce].[ccws_asset__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify ccwsassethistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]" and "[Silver].[salesforce].[ccws_asset_history__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify chatteractivity data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_ChatterActivity]" and "[Silver].[salesforce].[chatteractivity]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify dialer data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Dialer__c]" and "[Silver].[salesforce].[dialer__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify evaluation data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Evaluation__c]" and "[Silver].[salesforce].[evaluation__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify event data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Event]" and "[Silver].[salesforce].[event]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify leadhistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_LeadHistory]" and "[Silver].[salesforce].[leadhistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify note data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Note]" and "[Silver].[salesforce].[note]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify opportunity data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Opportunity]" and "[Silver].[salesforce].[opportunity]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify opportunitycontactrole data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_OpportunityContactRole]" and "[Silver].[salesforce].[opportunitycontactrole]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify orderitemhistory data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_OrderItemHistory]" and "[Silver].[salesforce].[orderitemhistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify surveyresponse data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Survey_Response__c]" and "[Silver].[salesforce].[survey_response__c]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify user data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_User]" and "[Silver].[salesforce].[user]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify workorderlineitem data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_WorkOrderLineItem]" and "[Silver].[salesforce].[workorderlineitem]"
#    Then the provoke salesforce table full data should match with key column Id
#
  Scenario: Verify workorder data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_WorkOrder]" and "[Silver].[salesforce].[workorder]"
    Then the provoke salesforce table full data should match with key column Id

  Scenario: Verify contact data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Contact]" and "[Silver].[salesforce].[contact]"
    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify asset data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Asset]" and "[Silver].[salesforce].[asset]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify campaign data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Campaign]" and "[Silver].[salesforce].[campaign]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify order data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Order]" and "[Silver].[salesforce].[order]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify orderitem data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_OrderItem]" and "[Silver].[salesforce].[orderitem]"
#    Then the provoke salesforce table full data should match with key column Id
#
#  Scenario: Verify product2 data tables between prodsql2 and silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
#    When I fetch provoke salesforce full data from "[SalesForce].[dbo].[SF_Product2]" and "[Silver].[salesforce].[product2]"
#    Then the provoke salesforce table full data should match with key column Id
