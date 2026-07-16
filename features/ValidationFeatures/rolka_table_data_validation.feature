Feature: Rolka Tables Data Validation

  Scenario: Verify rolka_dim_asset data consistency between Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_asset data between "Silver.clm.SF_Asset" and "Gold.rolka.DimAsset"
    Then a comparison report is generated for the rolka_dim_asset data

  Scenario: Verify rolka_dim_contact data consistency between Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_contact data between "Silver.clm.SF_Contact" and "Gold.rolka.DimContact"
    Then a comparison report is generated for the rolka_dim_contact data

  Scenario: Verify rolka_dim_document_status data consistency across Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_document_status data between "Silver.[clm].[SF_CustomerDocument]" and "Gold.[rolka].[DimDocumentStatus]"
    Then a comparison report is generated for the rolka_dim_document_status data

  Scenario: Verify rolka_dim_product data consistency between Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_product data between "Silver.clm.SF_Product2" and "Gold.rolka.DimProduct"
    Then a comparison report is generated for the rolka_dim_product data

  Scenario: Verify rolka_dim_response data consistency across Bronze, Silver, and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_response data between "Bronze.trsurd.RolkaResponse", "Silver.clm.TRSURD_RolkaResponse", and "Gold.rolka.DimRolkaResponse"
    Then a comparison report is generated for the rolka_dim_response data

  Scenario: Verify rolka_dim_rolka_review_status data consistency across Bronze, Silver, and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_rolka_review_status data between "Bronze.[trsurd].[RolkaReviewStatus]", "Silver.[clm].[TRSURD_RolkaReviewStatus]", and "Gold.[rolka].[DimRolkaReviewStatus]"
    Then a comparison report is generated for the rolka_dim_rolka_review_status data

  Scenario: Verify rolka_dim_transunion_response data consistency between Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_dim_transunion_response data between "Silver.clm.SF_TransUnionResponse" and "Gold.rolka.DimTransUnionResponse"
    Then a comparison report is generated for the rolka_dim_transunion_response data

  Scenario: Verify rolka_DimAgent_table data consistency between Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_DimAgent_table data between "Silver.clm.SF_CustomerDocument" and "Gold.rolka.DimAgent"
    Then a comparison report is generated for the rolka_DimAgent_table data

  Scenario: Verify rolka_DimDocumentType_table data consistency between Silver and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_DimDocumentType_table data between "Silver.clm.SF_CustomerDocument" and "Gold.rolka.DimDocumentType"
    Then a comparison report is generated for the rolka_DimDocumentType_table data

  Scenario: Verify rolka_DimEvent_table data consistency between Bronze, Silver, and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_DimEvent_table data between "Bronze.trsurd.RolkaEvent", "Silver.clm.TRSURD_RolkaEvent", and "Gold.rolka.DimEvent"
    Then a comparison report is generated for the rolka_DimEvent_table data

  Scenario: Verify rolka_DimIDVstatus_table data consistency between Bronze, Silver, and Gold
    Given the database connections is established for fabric_dev
    When I compare rolka_DimIDVstatus_table data between "Bronze.trsurd.RolkaIDVStatus", "Silver.clm.TRSURD_RolkaIDVStatus", and "Gold.rolka.DimRolkaIDVStatus"
    Then a comparison report is generated for the rolka_DimIDVstatus_table data

  Scenario Outline: Verify rolka_FactDocument_table data consistency for a specific date
    Given the database connections is established for fabric_dev
    When I compare rolka_FactDocument_table data for <days_back> days back
    Then a comparison report is generated for the rolka_FactDocument_table data

    Examples:
      | days_back |
      | 92        |

  Scenario Outline: Verify rolka_FactRegistration_table data consistency for a specific date
    Given the database connections is established for fabric_dev
    When I compare rolka_FactRegistration_table data for <days_back> days back
    Then a comparison report is generated for the rolka_FactRegistration_table data

    Examples:
      | days_back |
      | 88        |

  Scenario Outline: Verify rolka_FactUsage_table data consistency for a specific date
    Given the database connections is established for fabric_dev
    When I compare rolka_FactUsage_table data for <days_back> days back
    Then a comparison report is generated for the rolka_FactUsage_table data

    Examples:
      | days_back |
      | 88        |

  Scenario: Verify rolka_ProcessStatus_table data consistency between Bronze and Silver
    Given the database connections is established for fabric_dev
    When I compare rolka_ProcessStatus_table data between "Bronze.trsurd.ProcessStatus" and "Silver.clm.TRSURD_ProcessStatus"
    Then a comparison report is generated for the rolka_ProcessStatus_table data

  Scenario Outline: Verify rolka_TRSURDcustomer_table data consistency for a specific date
    Given the database connections is established for fabric_dev
    When I compare rolka_TRSURDcustomer_table data for <days_back> days back
    Then a comparison report is generated for the rolka_TRSURDcustomer_table data

    Examples:
      | days_back |
      | 89        |

  Scenario Outline: Verify rolka_TRSURDDocument data consistency for a specific date
    Given the database connections is established for fabric_dev
    When I compare rolka_TRSURDDocument data for <days_back> days back
    Then a comparison report is generated for the rolka_TRSURDDocument data

    Examples:
      | days_back |
      | 89        |