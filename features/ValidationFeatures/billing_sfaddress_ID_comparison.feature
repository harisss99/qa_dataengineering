Feature: billing_address

  Scenario: Verify address data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch Id data for "2025-05-22" from "[SalesForce].[dbo].[SF_Addresses__c]" and "[Bronze].[salesforcebilling].[Addresses__c]"
    Then the full data should match