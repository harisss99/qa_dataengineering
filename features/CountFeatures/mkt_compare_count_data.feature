Feature: Compare counts Between Bronze and Silver Tables

  @regression @bronzetosilver
  Scenario: Verify asset counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[Asset]" and "[Silver].[clm].[SF_Asset]" with respect to "AssetCount"
    Then the data should match for column "AssetCount"

  @regression @bronzetosilver
  Scenario: Verify campaign counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[Campaign]" and "Silver.[clm].[SF_Campaign]" with respect to "CampaignCount"
    Then the data should match for column "CampaignCount"

  @regression @bronzetosilver
  Scenario: Verify contact counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "[Bronze].[salesforce].[Contact]" and "Silver.[clm].[SF_Contact]" with respect to "ContactCount"
    Then the data should match for column "ContactCount"

  @regression @bronzetosilver
  Scenario: Verify lead counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[Lead]" and "Silver.[clm].[SF_Lead]" with respect to "LeadCount"
    Then the data should match for column "LeadCount"

  @regression @bronzetosilver
  Scenario: Verify order counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[Order]" and "Silver.[clm].[SF_Order]" with respect to "OrderCount"
    Then the data should match for column "OrderCount"

  @regression @bronzetosilver
  Scenario: Verify orderItem counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[OrderItem]" and "Silver.[clm].[SF_OrderItem]" with respect to "OrderItemCount"
    Then the data should match for column "OrderItemCount"

  @regression @bronzetosilver
  Scenario: Verify product2 counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[Product2]" and "Silver.[clm].[SF_Product2]" with respect to "Product2Count"
    Then the data should match for column "Product2Count"

  @regression @bronzetosilver
  Scenario: Verify workOrder counts between Bronze and Silver
    Given the database connections are established for "Bronze" and "Silver" in "fabric_prod"
    When I fetch data from "Bronze.[salesforce].[WorkOrder]" and "Silver.[clm].[SF_WorkOrder]" with respect to "WorkOrderCount"
    Then the data should match for column "WorkOrderCount"
