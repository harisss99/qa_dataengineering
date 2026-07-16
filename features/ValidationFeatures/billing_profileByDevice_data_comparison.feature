Feature: billing_ProfileByDevice

  Scenario: Verify ProfileByDevice data tables between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch datewise data from "CC_CDR.dbo.ProfileByDevice" and "Silver.billing_hist.ProfileByDevice" with respect to column "dbInserted" for 1 days ago
    Then the data should match
