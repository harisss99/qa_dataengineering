Feature: Provoke Alorica validation between prodsql2 and Fabric


  Scenario: Validate AloricaReconciliation data consistency between prodsql2 and Fabric
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I compare data between "[Alorica].[dbo].[AloricaReconciliation]" and "Bronze.[Alorica].[AloricaReconciliation]"
    Then a comparison report is generated for the AloricaReconciliation data
