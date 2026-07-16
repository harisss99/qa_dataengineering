Feature:  Billing salesforce tables count Compare

  Scenario: Verify Connection is established and a high level count compare for Asset
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Asset]" and "[Silver].[billing].[SF_Asset]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for AssetHistory
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_AssetHistory]" and "[Silver].[billing].[SF_AssetHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for Contact
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_Contact]" and "[Silver].[billing].[SF_Contact]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for ContactHistory
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_ContactHistory]" and "[Silver].[billing].[SF_ContactHistory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for RecordType
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "[SalesForce].[dbo].[SF_RecordType]" and "[Silver].[billing].[SF_RecordType]"
    Then A report is generated for the overall count comparison between two tables

