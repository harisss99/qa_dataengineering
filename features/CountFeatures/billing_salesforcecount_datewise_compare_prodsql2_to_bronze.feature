Feature:  Billing tables count Compare

  Scenario: Verify Connection is established and a high level count compare for Addresses__c
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_Addresses__c]" and "[Bronze].[salesforcebilling].[Addresses__c]" with respect to "Count"
    Then the data should match for column "Count"

  Scenario: Verify Connection is established and a high level count compare for Asset
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_Asset]" and "[Bronze].[salesforcebilling].[Asset]" with respect to "Count"
    Then the data should match for column "Count"

  Scenario: Verify Connection is established and a high level count compare for AssetHistory
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_AssetHistory]" and "[Bronze].[salesforcebilling].[AssetHistory]" with respect to "Count"
    Then the data should match for column "Count"

  Scenario: Verify Connection is established and a high level count compare for Contact
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_Contact]" and "[Bronze].[salesforcebilling].[Contact]" with respect to "Count"
    Then the data should match for column "Count"

  Scenario: Verify Connection is established and a high level count compare for ContactHistory
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_ContactHistory]" and "[Bronze].[salesforcebilling].[ContactHistory]" with respect to "Count"
    Then the data should match for column "Count"

  Scenario: Verify Connection is established and a high level count compare for RecordType
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_RecordType]" and "[Bronze].[salesforcebilling].[RecordType]" with respect to "Count"
    Then the data should match for column "Count"