Feature: Compare counts Between prodsql2 and Silver Tables

  @regression @prodtosilver
  Scenario: Verify asset counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_Asset]" and "[Silver].[clm].[SF_Asset]" with respect to "AssetCount"
    Then the data should match for column "AssetCount"

  @regression @prodtosilver
  Scenario: Verify campaign counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_Campaign]" and "Silver.[clm].[SF_Campaign]" with respect to "CampaignCount"
    Then the data should match for column "CampaignCount"

  @regression @prodtosilver
  Scenario: Verify contact counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_Contact]" and "Silver.[clm].[SF_Contact]" with respect to "ContactCount"
    Then the data should match for column "ContactCount"

  @regression @prodtosilver
  Scenario: Verify lead counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_Lead]" and "Silver.[clm].[SF_Lead]" with respect to "LeadCount"
    Then the data should match for column "LeadCount"

  @regression @prodtosilver
  Scenario: Verify order counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_Order]" and "Silver.[clm].[SF_Order]" with respect to "OrderCount"
    Then the data should match for column "OrderCount"

  @regression @prodtosilver
  Scenario: Verify orderItem counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_OrderItem]" and "Silver.[clm].[SF_OrderItem]" with respect to "OrderItemCount"
    Then the data should match for column "OrderItemCount"

  @regression @prodtosilver
  Scenario: Verify product2 counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_Product2]" and "Silver.[clm].[SF_Product2]" with respect to "Product2Count"
    Then the data should match for column "Product2Count"

  @regression @prodtosilver
  Scenario: Verify workOrder counts between prodsql2 and Silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_prod"
    When I fetch data from "[SalesForce].[dbo].[SF_WorkOrder]" and "Silver.[clm].[SF_WorkOrder]" with respect to "WorkOrderCount"
    Then the data should match for column "WorkOrderCount"
