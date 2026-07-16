Feature: billing_recordtype

  Scenario: Verify recordtype data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch Id data for "2024-06-11" from "[SalesForce].[dbo].[SF_RecordType]" and "[Bronze].[salesforcebilling].[RecordType]"
    Then the full data should match