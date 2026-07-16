Feature: billing_OperatorInfo

  Scenario: Verify OperatorInfo data tables between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full data from "CC_CDR.dbo.OperatorInfo" and "billing_hist.OperatorInfo"
    Then the data should match