Feature:  Billing tables count Compare

  Scenario: Verify Connection is established and a high level count compare for Addresses__c
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Addresses__c]" and "[Bronze].[salesforcebilling].[Addresses__c]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for Asset
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Asset]" and "[Bronze].[salesforcebilling].[Asset]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for AssetHistory
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_AssetHistory]" and "[Bronze].[salesforcebilling].[AssetHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for Contact
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Contact]" and "[Bronze].[salesforcebilling].[Contact]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for ContactHistory
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_ContactHistory]" and "[Bronze].[salesforcebilling].[ContactHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for RecordType
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_RecordType]" and "[Bronze].[salesforcebilling].[RecordType]"
    Then A report is generated for the overall count comparison between two tables
