Feature: Provoke RingCentral Tables Data Validation

  Scenario: Verify RingCentral_AbandonSkill data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AbandonSkill]" and "Bronze.[ringcentral].[RingCentral_AbandonSkill]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AgentSkills data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AgentSkills]" and "Bronze.[ringcentral].[RingCentral_AgentSkills]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AgentStateLog data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AgentStateLog]" and "Bronze.[ringcentral].[RingCentral_AgentStateLog]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AgentSummary data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AgentSummary]" and "Bronze.[ringcentral].[RingCentral_AgentSummary]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AgentTime data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AgentTime]" and "Bronze.[ringcentral].[RingCentral_AgentTime]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AgentTimeTTS data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AgentTimeTTS]" and "Bronze.[ringcentral].[RingCentral_AgentTimeTTS]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AgentTimecard data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AgentTimecard]" and "Bronze.[ringcentral].[RingCentral_AgentTimecard]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_AllAttempts data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_AllAttempts]" and "Bronze.[ringcentral].[RingCentral_AllAttempts]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_CDR data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_CDR]" and "Bronze.[ringcentral].[RingCentral_CDR]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_Agents data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_Agents]" and "Bronze.[ringcentral].[RingCentral_Agents]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_CallDetail data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_CallDetail]" and "Bronze.[ringcentral].[RingCentral_CallDetail]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_CallDetailHistory data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_CallDetailHistory]" and "Bronze.[ringcentral].[RingCentral_CallDetailHistory]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_CallDetail_2 data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_CallDetail_2]" and "Bronze.[ringcentral].[RingCentral_CallDetail_2]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_CallDetail_2_History data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_CallDetail_2_History]" and "Bronze.[ringcentral].[RingCentral_CallDetail_2_History]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_Campaigns data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_Campaigns]" and "Bronze.[ringcentral].[RingCentral_Campaigns]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_ContactEndReason data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_ContactEndReason]" and "Bronze.[ringcentral].[RingCentral_ContactEndReason]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_ContactTime data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_ContactTime]" and "Bronze.[ringcentral].[RingCentral_ContactTime]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_ContactTimeTTS data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_ContactTimeTTS]" and "Bronze.[ringcentral].[RingCentral_ContactTimeTTS]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_ExpandedCallDetail data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_ExpandedCallDetail]" and "Bronze.[ringcentral].[RingCentral_ExpandedCallDetail]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_ListInventorybyModified data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_ListInventorybyModified]" and "Bronze.[ringcentral].[RingCentral_ListInventorybyModified]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_Media data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_Media]" and "Bronze.[ringcentral].[RingCentral_Media]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_SkillDetail data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_SkillDetail]" and "Bronze.[ringcentral].[RingCentral_SkillDetail]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_Skills data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_Skills]" and "Bronze.[ringcentral].[RingCentral_Skills]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_State data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_State]" and "Bronze.[ringcentral].[RingCentral_State]"
    Then the ring central table full data should match

  Scenario: Verify RingCentral_Teams data consistency between prod and Bronze
    Given the database connections are established for "prodsql2/prod" and "Bronze" in "fabric_prod"
    When I fetch ringcentral full data from "[ADF].[Staging].[RingCentral_Teams]" and "Bronze.[ringcentral].[RingCentral_Teams]"
    Then the ring central table full data should match