Feature: Billing_contacthistory

  Scenario: Verify contacthistory counts between prodsql2 and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch billing table "Field"wise counts between "[SalesForce].[dbo].[SF_ContactHistory]" and "[Bronze].[salesforcebilling].[ContactHistory]"
    Then the billing data should match

