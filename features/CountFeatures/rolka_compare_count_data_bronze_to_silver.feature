Feature: Compare counts Between Bronze and Silver Tables

  @regression @bronzetosilver
  Scenario: Verify auditlog counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch data from "[Bronze].[salesforce].[Audit_Log__c]" and "[Silver].[clm].[SF_AuditLog]" with respect to "AuditLogCount"
    Then the data should match for column "AuditLogCount"

  @regression @bronzetosilver
  Scenario: Verify ContactHistory counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch data from "[Bronze].[salesforce].[ContactHistory]" and "[Silver].[clm].[SF_ContactHistory]" with respect to "ContactHistoryCount"
    Then the data should match for column "ContactHistoryCount"

  @regression @bronzetosilver
  Scenario: Verify CustomerDocument counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch data from "[Bronze].[salesforce].Customer_Document__c" and "[Silver].[clm].SF_CustomerDocument" with respect to "CustomerDocumentCount"
    Then the data should match for column "CustomerDocumentCount"

  @regression @bronzetosilver
  Scenario: Verify TransUnionResponse counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch data from "[Bronze].[salesforce].[TransUnion_Response__c]" and "[Silver].[clm].SF_TransUnionResponse" with respect to "Count"
    Then the data should match for column "Count"


  @regression @bronzetosilver
  Scenario: Verify Users counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch data from "[Bronze].[salesforce].[User]" and "[Silver].[clm].[SF_User]" with respect to "UsersCount"
    Then the data should match for column "UsersCount"
