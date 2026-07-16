Feature: Forecast And Budget Feature


#  Scenario Outline: Validate <tab_name> Base Criteria check
#    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
#    When I run the base criteria check for "<tab_name>" with scenarioid "<scenarioid>" and start date "<datadate>" and initiated date "<initiated_date>"
#    Then the result should be empty
#
#    Examples:
#      | tab_name           | scenarioid | datadate   | initiated_date |
#      | Consensus Forecast | 1          | 09/01/2025 | 2025-09-01     |
#      | Consensus Budget   | 2          | 09/01/2025 | 2025-09-01     |
#      | Consensus Forecast | 1          | 09/02/2025 | 2025-09-01     |
#      | Consensus Budget   | 2          | 09/02/2025 | 2025-09-01     |
#      | Consensus Forecast | 1          | 09/03/2025 | 2025-09-01     |
#      | Consensus Budget   | 2          | 09/03/2025 | 2025-09-01     |

  Scenario Outline: Validate Duplicate check
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I run the duplicate check query for scenarioid "<scenarioid>"
    Then the duplicate check result should be empty

    Examples:
      | scenarioid |
      | 1          |
      | 2          |