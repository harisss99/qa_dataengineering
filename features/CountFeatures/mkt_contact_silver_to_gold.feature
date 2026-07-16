Feature: Compare counts Between Silver and Gold Tables

  @regression @silvertogold
  Scenario: Verify contact counts between Silver and Gold
    Given the database connections are established for "Silver" and "Gold" in "fabric_prod"
    When I fetch data from "[Silver].[clm].[SF_Contact]" using custom function and "[Gold].[mkt].[DimContact]" with respect to "Channel"
    Then the data should match

  @regression @silvertogold
  Scenario: Verify contact counts between Silver and Gold
    Given the database connections are established for "Silver" and "Gold" in "fabric_prod"
    When I fetch data from "Silver.[clm].[SF_Contact]" using custom function and "[Gold].[mkt].[DimContact]" with respect to "Type"
    Then the data should match