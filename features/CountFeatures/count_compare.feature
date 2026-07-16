Feature: Count Compare
#
#  Scenario: Verify Connection is established and a high level count compare
#    Given the database connections is established for fabric_prod
#    When I compare total counts between "Bronze.[salesforce].[Asset]" and "[Silver].[clm].[SF_Asset]"
#    Then A report is generated for the overall count comparison between two tables
#
  Scenario: Verify Connection is established and compare counts for each date
    Given the database connections is established for fabric_prod
    When I compare counts between "Bronze.[salesforce].[Asset]" with date column "CreatedDate" and "[Silver].[clm].[SF_Asset]" with date column "CreatedDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date
#
#  Scenario: Verify Connection is established and a count compare on specific date
#    Given the database connections is established for fabric_prod
#    When I compare counts between "Gold.[mktstage].[SFData]" with source date column "OrderDate" and "[Gold].[mktstage].[FactOrder]" with target date column "OrderDateKey" on 1 days back
#    Then A report is generated for the count comparison between two tables on specific date
#
#  Scenario: Verify Connection is established and a high level count compare for DimLead
#    Given the database connections is established for fabric_prod
#    When I compare total counts between "[Gold].[mktstage].[SFData]" and "[Gold].[mkt].[FactLead]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and a high level count compare for FactOrder
#    Given the database connections is established for fabric_prod
#    When I compare total counts between "[Gold].[mktstage].[SFData]" and "[Gold].[mktstage].[FactOrder]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and a high level count compare for FactWorkOrder
#    Given the database connections is established for fabric_prod
#    When I compare total counts between "[Gold].[mktstage].[SFData]" and "[Gold].[mktstage].[FactWorkOrder]"
#    Then A report is generated for the overall count comparison between two tables
#
#  Scenario: Verify Connection is established and a count compare on specific date for FactLead
#    Given the database connections is established for fabric_prod
#    When I compare counts between "Gold.[mktstage].[SFData]" with source date column "LeadDate" and "[Gold].[mkt].[FactLead]" with target date column "LeadDateKey" on 1 days back
#    Then A report is generated for the count comparison between two tables on specific date
#
#  Scenario: Verify Connection is established and a count compare on specific date for FactOrder
#    Given the database connections is established for fabric_prod
#    When I compare counts between "Gold.[mktstage].[SFData]" with source date column "OrderDate" and "[Gold].[mkt].[FactOrder]" with target date column "OrderDateKey" on 1 days back
#    Then A report is generated for the count comparison between two tables on specific date
#
