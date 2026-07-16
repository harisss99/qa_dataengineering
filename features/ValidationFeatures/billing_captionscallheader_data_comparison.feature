Feature: billing_Captions_Call_Header

  Scenario: Verify Captions_Call_Header data tables between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch datewise data from "CC_CDR.dbo.Captions_Call_Header" and "Silver.billing_hist.Captions_Call_Header" with respect to column "InsertDate" for 1 days ago
    Then the data should match
