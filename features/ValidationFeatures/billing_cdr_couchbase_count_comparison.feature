Feature: billing_callType

  Scenario: Verify CallType data tables between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_dev"
    When I fetch calltype data from "[CC_CDR].[CB].[CallType]" and "[Bronze].[couchbase].[callTypes]"
    Then the data should match