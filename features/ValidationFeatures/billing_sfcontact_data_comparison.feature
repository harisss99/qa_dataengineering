Feature: billing_contact

  Scenario: Verify contact data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch full data for "2025-05-22" from "[SalesForce].[dbo].[SF_Contact]" and "[Bronze].[salesforcebilling].[Contact]"
    Then the full data should match