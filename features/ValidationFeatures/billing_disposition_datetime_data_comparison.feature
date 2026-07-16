Feature: billing_disposition_datetime

  Scenario Outline: Verify disposition datetime data tables between prodsql2 and bronze
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_test"
    When I fetch disposition datetime data from "[BI_OLAP].[dbo].[vw_F_CallData_Details]" and "[Silver].[billing].[cdr_cleanse]" from 2025-06-01 to 2025-06-30 for <Dispositions>
    Then the billing disposition table full data should match with key column SessionID,ConvoID

    Examples:
      | Dispositions                    |
      | No TDN                         |
      | Tech Issue SOS                |
      | ASR Different Language        |
      | ASR LDQS is NULL              |
      | ASR Questionable Long Calls   |
      | ASR Supplemental Info Missing |
      | Audio Call 933                |
      | Call Abandon                  |
      | Caption Number 100XXXXXXX     |
      | Caption and Voice are the same # |
      | Deactivated User in SF        |
      | Email Group                   |
      | Emp Audio Number Match CC     |
      | Emp Captions Number Match     |
      | Emp Voice Number Match        |
      | Internal User Filter UserID   |
      | No Answer Time                |
      | No Caption Phone Number       |
      | No Convo Time                 |
      | SOS ASR Shutdown No Captions  |
      | User Filter Convo ID (N)      |
      | User Filter Convo ID (X)      |
      | User Filter ESN               |
      | User Filter UserID            |
      | User Overlaps                 |