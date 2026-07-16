Feature:  Billing tables count Compare

  Scenario: Verify Connection is established and a high level count compare for CallType
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.CallType" and "Silver.billing_hist.CallType"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for Captions_Call_Detail_Setec
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.Captions_Call_Detail_Setec" and "Silver.billing_hist.Captions_Call_Detail_Setec"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for Captions_Call_Header
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.Captions_Call_Header" and "Silver.billing_hist.Captions_Call_Header"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for OperatorInfo
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.OperatorInfo" and "Silver.billing_hist.OperatorInfo"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for operatorsessions
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.operatorsessions" and "Silver.billing_hist.operatorsessions"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for ProfileByDevice
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.ProfileByDevice" and "Silver.billing_hist.ProfileByDevice"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for ProfileByDevice_Hist
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.ProfileByDevice_Hist" and "Silver.billing_hist.ProfileByDevice_Hist"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for ReplicaCaptions_Call_Detail
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.ReplicaCaptions_Call_Detail" and "Silver.billing_hist.ReplicaCaptions_Call_Detail"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for ReplicaCaptions_Call_Header
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "CC_CDR.dbo.ReplicaCaptions_Call_Header" and "Silver.billing_hist.ReplicaCaptions_Call_Header"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for asr_cdr
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "Couchbase.dbo.asr_cdr" and "Silver.billing_hist.asr_cdr"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and a high level count compare for asr_cdr_vendor
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I compare billing table total counts between "Couchbase.dbo.asr_cdr_vendor" and "Silver.billing_hist.asr_cdr_vendor"
    Then A report is generated for the overall count comparison between two tables












