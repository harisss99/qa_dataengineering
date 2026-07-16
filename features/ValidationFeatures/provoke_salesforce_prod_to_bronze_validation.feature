Feature: Provoke Salesforce Tables Data Validation

#  Scenario Outline: Verify SF_CaseHistory data consistency for a specific date
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
#    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_CaseHistory]" and "Bronze.[salesforce].[CaseHistory]"
#    Then the provoke salesforce table full data should match with key column Id
#
#    Examples:
#      | days_back |
#      | 7         |
#
#  Scenario Outline: Verify SF_AccountHistory data consistency for a specific date
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
#    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_AccountHistory]" and "Bronze.[salesforce].[AccountHistory]"
#    Then the provoke salesforce table full data should match with key column Id
#    Examples:
#      | days_back |
#      | 7         |
#
#  Scenario Outline: Verify SF_AssetHistory data consistency for a specific date
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
#    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_AssetHistory]" and "Bronze.[salesforce].[AssetHistory]"
#    Then the provoke salesforce table full data should match with key column Id
#    Examples:
#      | days_back |
#      | 7         |
#
#  Scenario Outline: Verify SF_ContactHistory data consistency for a specific date
#    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
#    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_ContactHistory]" and "Bronze.[salesforce].[ContactHistory]"
#    Then the provoke salesforce table full data should match with key column Id
#    Examples:
#      | days_back |
#      | 3         |

  Scenario Outline: Verify SF_Dialer__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Dialer__c]" and "[salesforce].[Dialer__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 7         |

  Scenario Outline: Verify SF_LeadHistory data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_LeadHistory]" and "[salesforce].[LeadHistory]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 7         |

  Scenario Outline: Verify SF_Note data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Note]" and "[salesforce].[Note]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 315       |

  Scenario Outline: Verify SF_OpportunityContactRole data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_OpportunityContactRole]" and "[salesforce].[OpportunityContactRole]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2339      |

  Scenario Outline: Verify SF_OrderHistory data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_OrderHistory]" and "[salesforce].[OrderHistory]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_RecordType data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_RecordType]" and "[salesforce].[RecordType]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2424      |

  Scenario Outline: Verify SF_OrderItemHistory data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_OrderItemHistory]" and "[salesforce].[OrderItemHistory]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_Survey_Response__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Survey_Response__c]" and "[salesforce].[Survey_Response__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_TransUnion_Response__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_TransUnion_Response__c]" and "[salesforce].[TransUnion_Response__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_WorkOrderHistory data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_WorkOrderHistory]" and "[salesforce].[WorkOrderHistory]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_WorkOrderLineItem data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_WorkOrderLineItem]" and "[salesforce].[WorkOrderLineItem]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2075      |

  Scenario Outline: Verify SF_Addresses__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Addresses__c]" and "[salesforce].[Addresses__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_Audit_Log__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Audit_Log__c]" and "[salesforce].[Audit_Log__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_CCWS_Asset_History__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_CCWS_Asset_History__c]" and "[salesforce].[CCWS_Asset_History__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_CCWS_Asset__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_CCWS_Asset__c]" and "[salesforce].[CCWS_Asset__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_CampaignHistory data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_CampaignHistory]" and "[salesforce].[CampaignHistory]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_CampaignMember data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_CampaignMember]" and "[salesforce].[CampaignMember]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 7         |

  Scenario Outline: Verify SF_Event data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Event]" and "[salesforce].[Event]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 7         |

  Scenario Outline: Verify SF_User data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_User]" and "[salesforce].[User]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 40        |

  Scenario Outline: Verify SF_Account data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Account]" and "[salesforce].[Account]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 4         |

  Scenario Outline: Verify SF_Customer_Document__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Customer_Document__c]" and "[salesforce].[Customer_Document__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 4         |

  Scenario Outline: Verify SF_Evaluation__c data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Evaluation__c]" and "[salesforce].[Evaluation__c]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 4         |

  Scenario Outline: Verify SF_Opportunity data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Opportunity]" and "[salesforce].[Opportunity]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2352      |

  Scenario Outline: Verify SF_Task data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Task]" and "[salesforce].[Task]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 2         |

  Scenario Outline: Verify SF_Case data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_Case]" and "[salesforce].[Case]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 3         |

  Scenario Outline: Verify SF_OrderItem data consistency for a specific date
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data for <days_back> days back from "[SalesForce].[dbo].[SF_OrderItem]" and "[salesforce].[OrderItem]"
    Then the provoke salesforce table full data should match with key column Id
    Examples:
      | days_back |
      | 5         |

  Scenario: Verify SF_ChatterActivity data consistency
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch provoke salesforce data from "[SalesForce].[dbo].[SF_ChatterActivity]" and "Bronze.[salesforce].[ChatterActivity]"
    Then the provoke salesforce table full data should match with key column Id