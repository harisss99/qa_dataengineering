Feature: Billing Ref Tables Data Validation

  Scenario: Verify Ref_AreaCode data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_AreaCode]" and "[Silver].[billing].[ref_areacode]"
    Then the full data should match with key column NPA

#  Scenario: Verify Ref_CountryCode data consistency between prod and Silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
#    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_CountryCode]" and "[Silver].[billing].[Ref_CountryCode]"
#    Then the full data should match with key column CountryCode

  Scenario: Verify Ref_EmailGroup data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_EmailGroup]" and "[Silver].[billing].[Ref_EmailGroup]"
    Then the ref table full data should match

  Scenario: Verify Ref_EmployeePhoneNumber data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_EmployeePhoneNumber]" and "[Silver].[billing].[Ref_EmployeePhoneNumber]"
    Then the ref table full data should match

  Scenario: Verify Ref_ExternalIPAddress data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_ExternalIPAddress]" and "[Silver].[billing].[Ref_ExternalIPAddress]"
    Then the ref table full data should match

  Scenario: Verify Ref_InternalUserFilter data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_InternalUserFilter]" and "[Silver].[billing].[Ref_InternalUserFilter]"
    Then the ref table full data should match

  Scenario: Verify Ref_InternationalCallCodes data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_InternationalCallCodes]" and "[Silver].[billing].[ref_internationalcallcodes]"
    Then the ref table full data should match

  Scenario: Verify Ref_InternationalTollFree data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_InternationalTollFree]" and "[Silver].[billing].[ref_internationaltollfree]"
    Then the ref table full data should match

  Scenario: Verify Ref_InternalIPAddress data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_InternalIPAddress]" and "[Silver].[billing].[Ref_InternalIPAddress]"
    Then the ref table full data should match

  Scenario: Verify Ref_NumberFilter data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_NumberFilter]" and "[Silver].[billing].[Ref_NumberFilter]"
    Then the ref table full data should match

  Scenario: Verify Ref_ReverseFilter data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].Ref_ReverseFilter" and "[Silver].[billing].Ref_ReverseFilter"
    Then the ref table full data should match

  Scenario: Verify Ref_UserFilter data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_UserFilter]" and "[Silver].[billing].[Ref_UserFilter]"
    Then the ref table full data should match

#  Scenario: Verify Ref_UserInfo data consistency between prod and Silver
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
#    When I fetch refUserInfo full data from "[BI_OLAP].[dbo].[Ref_UserInfo]" and "[Silver].[billing].[Ref_UserInfo]"
#    Then the ref table full data should match

  Scenario: Verify Ref_EmailAddress data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].Ref_EmailAddress" and "[Silver].[billing].Ref_EmailAddress"
    Then the ref table full data should match

  Scenario: Verify Ref_ProblemReport data consistency between prod and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch ref full data from "[BI_OLAP].[dbo].[Ref_ProblemReport]" and "[Silver].[billing].[Ref_ProblemReport]"
    Then the ref table full data should match