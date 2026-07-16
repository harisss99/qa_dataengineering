Feature: Provoke UPS Tables Data Validation

  Scenario: Verify UPS_QuantumView_Delivery data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_QuantumView_Delivery]" and "[ups].[UPS_QuantumView_Delivery_Historical]"
    Then the ups table full data should match

  Scenario: Verify UPS_QuantumView_Exception data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_QuantumView_Exception]" and "[ups].[UPS_QuantumView_Exception_Historical]"
    Then the ups table full data should match

  Scenario: Verify UPS_QuantumView_Generic data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_QuantumView_Generic]" and "[ups].[UPS_QuantumView_Generic_Historical]"
    Then the ups table full data should match

  Scenario: Verify UPS_QuantumView_Manifest data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_QuantumView_Manifest]" and "[ups].[UPS_QuantumView_Manifest_Historical]"
    Then the ups table full data should match

  Scenario: Verify UPS_QuantumView_Origin data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_QuantumView_Origin]" and "[ups].[UPS_QuantumView_Origin_Historical]"
    Then the ups table full data should match

  Scenario: Verify UPS_InvoiceDetail data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_InvoiceDetail]" and "[ups].[UPS_InvoiceDetail]"
    Then the ups table full data should match

  Scenario: Verify UPS_InvoiceAggregated data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_InvoiceAggregated]" and "[ups].[UPS_InvoiceAggregated]"
    Then the ups table full data should match

  Scenario: Verify UPS_Tracking data consistency between prod and bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_test"
    When I fetch UPS full data from "[ADF].[Staging].[UPS_Tracking]" and "[ups].[UPS_Tracking]"
    Then the ups table full data should match