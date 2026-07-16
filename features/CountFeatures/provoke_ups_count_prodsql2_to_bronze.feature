Feature: Provoke UPS Count ProdSql2 To Bronze

#  Scenario: Verify Connection is established and high level count comparison for QuantumView_Delivery current table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Delivery]" and "Bronze.[ups].[UPS_QuantumView_Delivery]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for QuantumView_Delivery historical table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Delivery]" and "Bronze.[ups].[UPS_QuantumView_Delivery_Historical]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Exception current table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Exception]" and "Bronze.[ups].[UPS_QuantumView_Exception]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Exception historical table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Exception]" and "Bronze.[ups].[UPS_QuantumView_Exception_Historical]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Generic current table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Generic]" and "Bronze.[ups].[UPS_QuantumView_Generic]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Generic historical table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Generic]" and "Bronze.[ups].[UPS_QuantumView_Generic_Historical]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Manifest current table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Manifest]" and "Bronze.[ups].[UPS_QuantumView_Manifest]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Manifest current table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Manifest]" and "Bronze.[ups].[UPS_QuantumView_Manifest_Historical]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Origin table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Origin]" and "Bronze.[ups].[UPS_QuantumView_Origin]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Origin current table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Origin]" and "Bronze.[ups].[UPS_QuantumView_Origin]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_QuantumView_Origin historical table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_QuantumView_Origin]" and "Bronze.[ups].[UPS_QuantumView_Origin_Historical]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_Tracking table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_Tracking]" and "Bronze.[ups].[UPS_Tracking]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_InvoiceAggregated table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_InvoiceAggregated]" and "Bronze.[ups].[UPS_InvoiceAggregated]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and high level count comparison for UPS_InvoiceDetail table
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
#    When I compare billing table total counts between "[ADF].[Staging].[UPS_InvoiceDetail]" and "Bronze.[ups].[UPS_InvoiceDetail]"
#    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and date level count comparison for QuantumView_Delivery current table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Delivery]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Delivery]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for QuantumView_Delivery historical table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Delivery]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Delivery_Historical]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Exception current table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Exception]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Exception]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Exception historical table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Exception]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Exception_Historical]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Generic current table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Generic]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Generic]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Generic historical table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Generic]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Generic_Historical]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Manifest current table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Manifest]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Manifest]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Manifest historical table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Manifest]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Manifest_Historical]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Origin current table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Origin]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Origin]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_QuantumView_Origin historical table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_QuantumView_Origin]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_QuantumView_Origin_Historical]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_Tracking table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_Tracking]" with date column "Created_DTTM" and "Bronze.[ups].[UPS_Tracking]" with date column "Created_DTTM" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_InvoiceAggregated table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_InvoiceAggregated]" with date column "InvoiceDate" and "Bronze.[ups].[UPS_InvoiceAggregated]" with date column "InvoiceDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for UPS_InvoiceDetail table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[ADF].[Staging].[UPS_InvoiceDetail]" with date column "InvoiceDate" and "Bronze.[ups].[UPS_InvoiceDetail]" with date column "InvoiceDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date
