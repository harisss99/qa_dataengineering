Feature: billing_cdr_couchbase

  Scenario: Verify cdr couchbase data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch datewise cdr data from "[CC_CDR].[dbo].[Captions_Call_Header]" and "[Bronze].[couchbase].[cdr]"
    Then the full data should match with key column sessionID

  Scenario: Verify asr cdr couchbase data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch asr cdr data from "[Couchbase].[dbo].[asr_cdr]" and "[Bronze].[couchbase].[asrCaptionRecords]"
    Then the full data should match with key column YR, MT, DY