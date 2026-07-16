Feature: Marketing Tables Data Validation

  Scenario: Verify mkt_DimAsset_table data consistency between mktstage.SFData and mkt.DimAsset
    Given the database connections is established for fabric_prod
    When I compare mkt_DimAsset_table data between "mktstage.SFData" and "mkt.DimAsset"
    Then a comparison report is generated for the mkt_DimAsset_table data

  Scenario: Verify mkt_DimAssetGroup_table data consistency between mkt.DimAsset and mkt.DimAssetGroup
    Given the database connections is established for fabric_prod
    When I compare mkt_DimAssetGroup_table data between "mkt.DimAsset" and "mkt.DimAssetGroup"
    Then a comparison report is generated for the mkt_DimAssetGroup_table data

  Scenario: Verify mkt_DimCampaign_table data consistency between Silver and mkt
    Given the database connections is established for fabric_prod
    When I compare mkt_DimCampaign_table data between "Silver.clm.SF_Campaign" and "mkt.DimCampaign"
    Then a comparison report is generated for the mkt_DimCampaign_table data

  Scenario: Verify mkt_DimContact_table data consistency between Silver and mkt
    Given the database connections is established for fabric_prod
    When I compare mkt_DimContact_table data between "Silver.clm.SF_Contact" and "mkt.DimContact"
    Then a comparison report is generated for the mkt_DimContact_table data

  Scenario Outline: Verify mkt_DimOrder_table data consistency for a specific date
    Given the database connections is established for fabric_prod
    When I compare mkt_DimOrder_table data for <days_back> days back
    Then a comparison report is generated for the mkt_DimOrder_table data

    Examples:
      | days_back |
      | 1         |
      | 3         |
      | 5         |

  Scenario Outline: Verify mkt_fact_lead data consistency for a specific date
    Given the database connections is established for fabric_prod
    When I compare mkt_fact_lead data for <days_back> days back
    Then a comparison report is generated for the mkt_fact_lead data

    Examples:
      | days_back |
      | 1         |
      | 2         |
      | 3         |

  Scenario Outline: Verify mkt_fact_order data consistency for a specific date
    Given the database connections is established for fabric_prod
    When I compare mkt_fact_order data for <days_back> days back
    Then a comparison report is generated for the mkt_fact_order data

    Examples:
      | days_back |
      | 1         |
      | 3         |
      | 5         |

  Scenario Outline: Verify mkt_FactSpend_table data consistency for a specific date
    Given the database connections is established for fabric_prod
    When I compare mkt_FactSpend_table data for <days_back> days back
    Then a comparison report is generated for the mkt_FactSpend_table data

    Examples:
      | days_back |
      | 1939      |
      | 1940      |
      | 1941      |

  Scenario: Verify factWorkOrder data tables between Stage and Gold
    Given the database connections are established for "Gold" and "Gold" in "fabric_prod"
    When I fetch factworkorder data using custom function from "[Gold].[mktstage].[SFData]" and "[Gold].[mkt].[FactWorkOrder]"
    Then the data should match for factWorkOrder source and target

  Scenario Outline: Verify mkt_ForeCast_table data consistency for a specific date
    Given the database connections is established for fabric_prod
    When I compare mkt_ForeCast_table data for <days_back> days back
    Then a comparison report is generated for the mkt_ForeCast_table data

    Examples:
      | days_back |
      | 800       |
      | 801       |
      | 802       |

  Scenario Outline: Verify mkt_SFData_table data consistency for a specific date
    Given the database connections is established for fabric_prod
    When I compare mkt_SFData_table data for <days_back> days back
    Then a comparison report is generated for the mkt_SFData_table data

    Examples:
      | days_back |
      | 88        |