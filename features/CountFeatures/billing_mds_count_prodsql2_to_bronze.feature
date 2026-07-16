Feature: MDS Count ProdSql2 To Bronze


#  Scenario: Verify Connection is established and high level count comparison for 10DNumInfo table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[10DNumInfo]" and "Bronze.[mds].[10DNumInfo]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for AreaCode table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[AreaCode]" and "Bronze.[mds].[AreaCode]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for CallCenterLocation table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[CallCenterLocation]" and "Bronze.[mds].[CallCenterLocation]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for CountryCode table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[CountryCode]" and "Bronze.[mds].[CountryCode]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for DeviceCategory table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[DeviceCategory]" and "Bronze.[mds].[DeviceCategory]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for EmailAddress table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[EmailAddress]" and "Bronze.[mds].[EmailAddress]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for EmailGroup table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[EmailGroup]" and "Bronze.[mds].[EmailGroup]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for ExternalIPAddress table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[ExternalIPAddress]" and "Bronze.[mds].[ExternalIPAddress]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for InternalIPAddress table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[InternalIPAddress]" and "Bronze.[mds].[InternalIPAddress]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for InternalUserFilter table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[InternalUserFilter]" and "Bronze.[mds].[InternalUserFilter]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for InternationalCallCodes table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[InternationalCallCodes]" and "Bronze.[mds].[InternationalCallCodes]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for InternationalTollFree table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[InternationalTollFree]" and "Bronze.[mds].[InternationalTollFree]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for MMSICampaignPhoneNumbers table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[MMSI_Campaign_PhoneNumbers]" and "Bronze.[mds].[MMSICampaignPhoneNumbers]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UserFilter table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[UserFilter]" and "Bronze.[mds].[UserFilter]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UserInfo table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[MDS].[mdm].[UserInfo]" and "Bronze.[mds].[UserInfo]"
#    Then A report is generated for the overall count comparison between two tables

    #date-level
  Scenario: Verify Connection is established and data level count comparison for 10DNumInfo table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[10DNumInfo]" with date column "DateActive" and "Bronze.[mds].[10DNumInfo]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for AreaCode table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[AreaCode]" with date column "EnterDateTime" and "Bronze.[mds].[AreaCode]" with date column "EnterDateTime" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for CallCenterLocation table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[CallCenterLocation]" with date column "Date_Center_Opened" and "Bronze.[mds].[CallCenterLocation]" with date column "Date_Center_Opened" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for CountryCode table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[CountryCode]" with date column "EnterDateTime" and "Bronze.[mds].[CountryCode]" with date column "EnterDateTime" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

 Scenario: Verify Connection is established and data level count comparison for DeviceCategory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[DeviceCategory]" with date column "EnterDateTime" and "Bronze.[mds].[DeviceCategory]" with date column "EnterDateTime" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for EmailAddress table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[EmailAddress]" with date column "DateActive" and "Bronze.[mds].[EmailAddress]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for EmailGroup table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[EmailGroup]" with date column "EnterDateTime" and "Bronze.[mds].[EmailGroup]" with date column "EnterDateTime" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for ExternalIPAddress table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[ExternalIPAddress]" with date column "DateActive" and "Bronze.[mds].[ExternalIPAddress]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for InternalIPAddress table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[InternalIPAddress]" with date column "DateActive" and "Bronze.[mds].[InternalIPAddress]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for InternalUserFilter table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[InternalUserFilter]" with date column "DateActive" and "Bronze.[mds].[InternalUserFilter]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for InternationalCallCodes table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[InternationalCallCodes]" with date column "EnterDateTime" and "Bronze.[mds].[InternationalCallCodes]" with date column "EnterDateTime" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

 Scenario: Verify Connection is established and data level count comparison for InternationalTollFree table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[InternationalTollFree]" with date column "DateActive" and "Bronze.[mds].[InternationalTollFree]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for MMSICampaignPhoneNumbers table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[MMSI_Campaign_PhoneNumbers]" with date column "StartDate" and "Bronze.[mds].[MMSICampaignPhoneNumbers]" with date column "StartDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for UserFilter table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[UserFilter]" with date column "DateActive" and "Bronze.[mds].[UserFilter]" with date column "DateActive" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and data level count comparison for UserInfo table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_dev"
    When I compare counts between "[MDS].[mdm].[UserInfo]" with date column "EnterDateTime" and "Bronze.[mds].[UserInfo]" with date column "EnterDateTime" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date