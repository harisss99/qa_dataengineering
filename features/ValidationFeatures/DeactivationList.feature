Feature: Update Deactivation List

  Scenario: Process Customer and Employee tabs for deactivation
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I process the deactivation list from "1501_DeactivationList.xlsx"
    Then the updated file should be generated successfully
