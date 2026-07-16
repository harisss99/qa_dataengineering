Feature: billing_operatorsessions

  Scenario: Verify operatorsessions data tables between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch datewise data from "CC_CDR.dbo.operatorsessions" and "Silver.billing_hist.operatorsessions" with respect to column "InsertDate" for 1 days ago
    Then the data should match
