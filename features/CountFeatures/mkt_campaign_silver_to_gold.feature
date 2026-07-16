Feature: Compare counts Between Silver and Gold Tables

  @regression @silvertogold
  Scenario: Verify campaign counts between Silver and Gold
    Given the database connections are established for "Silver" and "Gold" in "fabric_prod"
    When I fetch data from "[Silver].[clm].[SF_Campaign]" using custom function and "[Gold].[mkt].[DimCampaign]" with respect to "SubChannel"
    Then the data should match
