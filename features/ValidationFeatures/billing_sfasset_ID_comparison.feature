Feature: billing_asset

  Scenario: Verify asset data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch Id data for "2025-05-22" from "[SalesForce].[dbo].[SF_Asset]" and "[Bronze].[salesforcebilling].[Asset]"
    Then the full data should match