Feature: Provoke Bandwidth Tables Data Validation

  Scenario: Verify AlternateE911 data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[AlternateE911]" and "Bronze.[Bandwidth].[AlternateE911]"
    Then the bandwidth table full data should match

  Scenario: Verify BillingDataReport data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[BillingDataReport]" and "Bronze.[Bandwidth].[BillingDataReport]"
    Then the bandwidth table full data should match

  Scenario: Verify DisconnectedNumberDetails data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[DisconnectedNumberDetails]" and "Bronze.[Bandwidth].[DisconnectedNumberDetails]"
    Then the bandwidth table full data should match

  Scenario: Verify Inventory data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[Inventory]" and "Bronze.[Bandwidth].[Inventory]"
    Then the bandwidth table full data should match

  Scenario: Verify NewNumberDetails data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[NewNumberDetails]" and "Bronze.[Bandwidth].[NewNumberDetails]"
    Then the bandwidth table full data should match

  Scenario: Verify PhoneNumberDetails data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[PhoneNumberDetails]" and "Bronze.[Bandwidth].[PhoneNumberDetails]"
    Then the bandwidth table full data should match

  Scenario: Verify PortInOrders data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[PortInOrders]" and "Bronze.[Bandwidth].[PortInOrders]"
    Then the bandwidth table full data should match

  Scenario: Verify PortOutOrders data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke bandwidth full data from "[Bandwidth].[stage].[PortOutOrders]" and "Bronze.[Bandwidth].[PortOutOrders]"
    Then the bandwidth table full data should match