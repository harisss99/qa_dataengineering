Feature: Compare counts Between Bronze and Silver Tables

  @regression @bronzetosilver
  Scenario: Verify AssetCount between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch sf billing data from "[Bronze].[salesforcebilling].[Asset]" and " [Silver].[billing].[SF_Asset]" with respect to "AssetCount"
    Then the data should match for column "AssetCount"

  @regression @bronzetosilver
  Scenario: Verify AssetHistoryCount between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch sf history billing data from "[Bronze].[salesforcebilling].[AssetHistory]" and "[Silver].[billing].[SF_AssetHistory]" with respect to "AssetHistoryCount"
    Then the data should match for column "AssetHistoryCount"

  @regression @bronzetosilver
  Scenario: Verify ContactCount between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch sf billing data from "[Bronze].[salesforcebilling].[Contact]" and "[Silver].[billing].[SF_Contact]" with respect to "ContactCount"
    Then the data should match for column "ContactCount"

  @regression @bronzetosilver
  Scenario: Verify ContactHistoryCount between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch sf history billing data from "[Bronze].[salesforcebilling].[ContactHistory]" and "[Silver].[billing].[SF_ContactHistory]" with respect to "ContactHistoryCount"
    Then the data should match for column "ContactHistoryCount"

  @regression @bronzetosilver
  Scenario: Verify RecordTypeCount between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_dev"
    When I fetch sf billing data from "[Bronze].[salesforcebilling].[RecordType]" and " [Silver].[billing].[SF_RecordType]" with respect to "RecordTypeCount"
    Then the data should match for column "RecordTypeCount"