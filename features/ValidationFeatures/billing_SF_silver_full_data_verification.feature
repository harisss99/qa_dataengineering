Feature: billing full data verification prodsql2 to silver

  Scenario: Verify RecordType data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full billing sf recordtype data from "[SalesForce].[dbo].[SF_RecordType]" and "[Silver].[billing].[SF_RecordType]"
    Then the full billing sf data should match with key column Id

  Scenario: Verify Asset data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full billing sf asset data from "[SalesForce].[dbo].[SF_Asset]" and "[Silver].[billing].[SF_Asset]"
    Then the full billing sf data should match with key column Id,AccountId,ContactId

  Scenario: Verify contact data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full billing sf contact data from "[SalesForce].[dbo].[SF_Contact]" and "[Silver].[billing].[SF_Contact]"
    Then the full billing sf data should match with key column Id,AccountId

  Scenario: Verify contacthistory data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full billing sf contacthistory data from "[SalesForce].[dbo].[SF_ContactHistory]" and "[Silver].[billing].[SF_ContactHistory]"
    Then the full billing sf data should match with key column Id,ContactId

  Scenario: Verify assethistory data tables between prodsql2 and silver
    Given the database connections are established for "prodsql2/prod" and "Silver" in "fabric_dev"
    When I fetch full billing sf assethistory data from "[SalesForce].[dbo].[SF_AssetHistory]" and "[Silver].[billing].[SF_AssetHistory]"
    Then the full billing sf data should match with key column Id,AssetId