Feature: billing_callType

  Scenario: Verify CallType data tables between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full data from "CC_CDR.dbo.CallType" and "Silver.billing_hist.CallType"
    Then the data should match