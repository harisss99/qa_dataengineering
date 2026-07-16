Feature: Compare counts Between prodsql2 to gold Tables

  @regression @prodtogold
  Scenario: Verify asset counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data by "AssetCount" from "[Marketing].[dbo].[Dim_Asset]" and "Gold.[mkt].[DimAsset]"
    Then the data should match

  @regression @prodtogold
  Scenario: Verify campaign counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data by "CampaignID" from "[Marketing].[dbo].Dim_Campaign" and "Gold.[mkt].[DimCampaign]"
    Then the data should match

  @regression @prodtogold
  Scenario: Verify lead counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data by "LeadID" from "[Marketing].[dbo].Dim_Lead" and "Gold.[mkt].DimLead"
    Then the data should match

  @regression @prodtogold
  Scenario: Verify factlead counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data by "LeadDateKey" from "[Marketing].[dbo].[F_Lead]" and "Gold.[mkt].[FactLead]"
    Then the data should match

  @regression @prodtogold
  Scenario: Verify workOrder counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data from "[Marketing].[dbo].[F_WorkOrder]" and "[Gold].[mkt].[FactWorkOrder]" using custom functions
    Then the data should match

  @regression @prodtogold
  Scenario: Verify FactForecast counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data from "[Marketing].[dbo].[F_Budget]" and "[Gold].[mkt].[FactForecast]" using custom functions
    Then the data should match

  @regression @prodtogold
  Scenario: Verify FactSpend counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data from "[Marketing].[dbo].[F_Spend]" and "[Gold].[mkt].[FactSpend]" using custom functions
    Then the data should match

  @regression @prodtogold
  Scenario: Verify FactOrder counts between prodsql2 to gold
    Given the database connections are established for "prodsql2/prod" and "Gold" in "fabric_prod"
    When I fetch data from "[Marketing].[dbo].[F_Order]" and "[Gold].[mkt].[FactOrder]" using custom functions
    Then the data should match