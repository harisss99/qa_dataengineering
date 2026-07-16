Feature: billing_files_to_gold


  Scenario: Verify SOAA files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_SOAA_0.txt" and "[Gold].[billing].[SOAA]"
    Then the full data should match with key column ReportingDate

  Scenario: Verify SOAC files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_SOAC_0.txt" and "[Gold].[billing].[SOAC]"
    Then the full data should match with key column ReportingDate

  Scenario: Verify SOAI files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_SOAI_0.txt" and "[Gold].[billing].[SOAI]"
    Then the full data should match with key column ReportingDate

  Scenario: Verify CDR_C files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "CDR_C_2505.txt" and "GOLD.[billing].[CDR]" for C disposition
    Then the full data should match with key column CallID,ConversationID

  Scenario: Verify CDR_N files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "CDR_N_2505.txt" and "GOLD.[billing].[CDR]" for N disposition
    Then the full data should match with key column CallID,ConversationID

  Scenario: Verify CDR_X files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "CDR_X_2505.txt" and "GOLD.[billing].[CDR]"  for X disposition
    Then the full data should match with key column CallID,ConversationID

  Scenario: Verify CNTR files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_test"
    When I fetch gold data from "800551_2505_CNTR_0.txt" and "[Gold].[billing].[CNTR]"
    Then the billing full data should match

  Scenario: Verify IPAS files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_IPAS_0.txt" and "[Gold].[billing].[IPAS]"
    Then the full data should match with key column IPAddress

     Scenario: Verify ILOG files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_ILOG_0.txt" and "[Gold].[billing].[ILOG]"
    Then the full data should match with key column UserID

  Scenario: Verify RLOG files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_RLOG_0.txt" and "[Gold].[billing].[RLOG]"
    Then the billing full data should match

  Scenario: Verify ESNS files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_test"
    When I fetch gold data from "800551_2505_ESNS_0.txt" and "[Gold].[billing].[ESN]"
    Then the full data should match with key column ESN

  Scenario: Verify CDRI files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch cdri gold data from "800551_2505_CDRI_0.txt" and "[Gold].[billing].[CDR]"
    Then the full data should match with key column CallID,ConversationID

  Scenario: Verify NUMS files data and Gold tables
    Given the database connection is established for "Gold" in "fabric_dev"
    When I fetch gold data from "800551_2505_NUMS_0.txt" and "[Gold].[billing].[NUMS]"
    Then the full data should match with key column  Provider ID,Telephone Number

#  Scenario: Verify IESN files data and Gold tables
#    Given the database connection is established for "Gold" in "fabric_test"
#    When I fetch gold data from "800551_2505_IESN_0.txt" and "[Gold].[billing].[IESN]"
#    Then the billing full data should match
