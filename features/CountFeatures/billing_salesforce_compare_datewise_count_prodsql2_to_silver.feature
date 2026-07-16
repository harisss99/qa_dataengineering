Feature: Compare counts Between prodsql2 and Silver Tables

  @regression @prodtosilver
  Scenario: Verify asset counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_Asset]" and "[Silver].[billing].[SF_Asset]" with respect to "AssetCount"
    Then the data should match for column "AssetCount"

    @regression @prodtosilver
  Scenario: Verify asset history counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_AssetHistory]" and "[Silver].[billing].[SF_AssetHistory]" with respect to "AssetHistoryCount"
    Then the data should match for column "AssetHistoryCount"

  @regression @prodtosilver
  Scenario: Verify contact counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_Contact]" and "[Silver].[billing].[SF_Contact]" with respect to "ContactCount"
    Then the data should match for column "ContactCount"

    @regression @prodtosilver
  Scenario: Verify contact history counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_ContactHistory]" and "[Silver].[billing].[SF_ContactHistory]" with respect to "ContactHistoryCount"
    Then the data should match for column "ContactHistoryCount"

    @regression @prodtosilver
  Scenario: Verify recordtype counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch data from "[SalesForce].[dbo].[SF_RecordType]" and "[Silver].[billing].[SF_RecordType]" with respect to "RecordTypeCount"
    Then the data should match for column "RecordTypeCount"
