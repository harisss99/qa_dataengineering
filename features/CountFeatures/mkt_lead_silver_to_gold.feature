Feature: Compare counts Between Silver and Gold Tables

  @regression @silvertogold
  Scenario: Verify lead counts between Silver and Gold
    Given the database connections are established for "Silver" and "Gold" in "fabric_prod"
    When I fetch data from "silver.clm.[SF_Lead]" using custom function and "Gold.[mkt].[DimLead]" with respect to "SubChannel"
    Then the data should match
