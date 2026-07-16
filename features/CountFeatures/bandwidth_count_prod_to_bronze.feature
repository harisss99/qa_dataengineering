Feature: Bandwidth Count ProdSql To Bronze

  Scenario: Verify Connection is established and high level count comparison for AlternateE911 table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[AlternateE911]" and "Bronze.[Bandwidth].[AlternateE911]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for BillingDataReport table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[BillingDataReport]" and "Bronze.[Bandwidth].[BillingDataReport]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for DisconnectedNumberDetails table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[DisconnectedNumberDetails]" and "Bronze.[Bandwidth].[DisconnectedNumberDetails]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for Inventory table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[Inventory]" and "Bronze.[Bandwidth].[Inventory]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for NewNumberDetails table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[NewNumberDetails]" and "Bronze.[Bandwidth].[NewNumberDetails]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for PhoneNumberDetails table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[PhoneNumberDetails]" and "Bronze.[Bandwidth].[PhoneNumberDetails]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for PortInOrders table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[PortInOrders]" and "Bronze.[Bandwidth].[PortInOrders]"
    Then A report is generated for the overall count comparison between two tables

  Scenario: Verify Connection is established and high level count comparison for PortOutOrders table
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare billing table total counts between "[Bandwidth].[stage].[PortOutOrders]" and "Bronze.[Bandwidth].[PortOutOrders]"
    Then A report is generated for the overall count comparison between two tables

# Date Level Count

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_AlternateE911 table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[AlternateE911]" with date column "InsertDate" and "Bronze.[Bandwidth].[AlternateE911]" with date column "InsertDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_BillingDataReport table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[BillingDataReport]" with date column "InsertDate" and "Bronze.[Bandwidth].[BillingDataReport]" with date column "InsertDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_DisconnectedNumberDetails table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[DisconnectedNumberDetails]" with date column "CreatedDate" and "Bronze.[Bandwidth].[DisconnectedNumberDetails]" with date column "CreatedDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_Inventory table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[Inventory]" with date column "InsertDate" and "Bronze.[Bandwidth].[Inventory]" with date column "InsertDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_NewNumberDetails table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[NewNumberDetails]" with date column "CreatedDate" and "Bronze.[Bandwidth].[NewNumberDetails]" with date column "CreatedDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

Scenario: Verify Connection is established and date level count comparison for Bandwidth_PhoneNumberDetails table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[PhoneNumberDetails]" with date column "CreateDate" and "Bronze.[Bandwidth].[PhoneNumberDetails]" with date column "CreateDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_PortInOrders table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[PortInOrders]" with date column "CreatedDate" and "Bronze.[Bandwidth].[PortInOrders]" with date column "CreatedDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date

  Scenario: Verify Connection is established and date level count comparison for Bandwidth_PortOutOrders table
    Given the database connections are established for "prodsql2/prod" and "bronze" in "fabric_test"
    When I compare counts between "[Bandwidth].[stage].[PortOutOrders]" with date column "CreateDate" and "Bronze.[Bandwidth].[PortOutOrders]" with date column "CreateDate" with PST conversion false
    Then A report is generated for the count comparison between two tables for each date