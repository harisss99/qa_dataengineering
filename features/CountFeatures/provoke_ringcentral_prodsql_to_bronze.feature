Feature:  Provoke RingCentral Count Feature

#Teams
 Scenario: Compare row counts between staging and bronze RingCentral Teams tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_Teams]" and target table "Bronze.[ringcentral].[RingCentral_Teams]"
    Then generate a count comparison report between the source and target tables


#State
  Scenario: Compare row counts between staging and bronze RingCentral State tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_State]" and target table "Bronze.[ringcentral].[RingCentral_State]"
    Then generate a count comparison report between the source and target tables


# Skills
  Scenario: Compare row counts between staging and bronze RingCentral Skills tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_Skills]" and target table "Bronze.[ringcentral].[RingCentral_Skills]"
    Then generate a count comparison report between the source and target tables


# SkillDetail
  Scenario: Compare row counts between staging and bronze RingCentral SkillDetail tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_SkillDetail]" and target table "Bronze.[ringcentral].[RingCentral_SkillDetail]"
    Then generate a count comparison report between the source and target tables


 # Media
  Scenario: Compare row counts between staging and bronze RingCentral Media tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_Media]" and target table "Bronze.[ringcentral].[RingCentral_Media]"
    Then generate a count comparison report between the source and target tables


  # Campaigns
  Scenario: Compare row counts between staging and bronze RingCentral Campaigns tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_Campaigns]" and target table "Bronze.[ringcentral].[RingCentral_Campaigns]"
    Then generate a count comparison report between the source and target tables


  # Agents
  Scenario: Compare row counts between staging and bronze RingCentral Agents tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_Agents]" and target table "Bronze.[ringcentral].[RingCentral_Agents]"
    Then generate a count comparison report between the source and target tables


 #ListInventorybyModified
  Scenario: Compare datewise row counts between staging and bronze RingCentral ListInventorybyModified tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[Ringcentral_ListInventorybyModified]" with date column "DateOfCall" and "Bronze.[ringcentral].[RingCentral_ListInventorybyModified]" with date column "DateOfCall"
    Then A report is generated for the datewise row count comparison between two RC tables


#ExpandedCallDetail
  Scenario: Compare datewise row counts between staging and bronze RingCentral ExpandedCallDetail tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[Ringcentral_ExpandedCallDetail]" with date column "start_date" and "Bronze.[ringcentral].[RingCentral_ExpandedCallDetail]" with date column "start_date"
    Then A report is generated for the datewise row count comparison between two RC tables


 #ContactTimeTTS
  Scenario: Compare datewise row counts between staging and bronze RingCentral ContactTimeTTS tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_ContactTimeTTS]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_ContactTimeTTS]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables


#ContactTime
  Scenario: Compare datewise row counts between staging and bronze RingCentral ContactTime tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_ContactTime]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_ContactTime]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables


#ContactEndReason
  Scenario: Compare datewise row counts between staging and bronze RingCentral ContactEndReason tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_ContactEndReason]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_ContactEndReason]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables


 #CallDetail_2_History
  Scenario: Compare datewise row counts between staging and bronze RingCentral CallDetail_2_History tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_CallDetail_2_History]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_CallDetail_2_History]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables


 #CallDetail_2
  Scenario: Compare datewise row counts between staging and bronze RingCentral CallDetail_2 tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_CallDetail_2]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_CallDetail_2]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables


 #CallDetailHistory
  Scenario: Compare datewise row counts between staging and bronze RingCentral CallDetailHistory tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_CallDetailHistory]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_CallDetailHistory]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables


  #CallDetail
  Scenario: Compare datewise row counts between staging and bronze RingCentral CallDetail tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_CallDetail]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_CallDetail]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AbandonSkill
  Scenario: Compare datewise row counts between staging and bronze RingCentral AbandonSkill tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_AbandonSkill]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_AbandonSkill]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AgentSkills
  Scenario: Compare datewise row counts between staging and bronze RingCentral AgentSkills tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_AgentSkills]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_AgentSkills]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AgentStateLog
  Scenario: Compare row counts between staging and bronze RingCentral AgentStateLog tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_AgentStateLog]" and target table "Bronze.[ringcentral].[RingCentral_AgentStateLog]"
    Then generate a count comparison report between the source and target tables

  #AgentSummary
  Scenario: Compare datewise row counts between staging and bronze RingCentral AgentSummary tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_AgentSummary]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_AgentSummary]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AgentTime
  Scenario: Compare datewise row counts between staging and bronze RingCentral AgentTime tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_AgentTime]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_AgentTime]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AgentTimeTTS
  Scenario: Compare datewise row counts between staging and bronze RingCentral AgentTimeTTS tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_AgentTimeTTS]" with date column "Date" and "Bronze.[ringcentral].[RingCentral_AgentTimeTTS]" with date column "Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AgentTimecard
  Scenario: Compare datewise row counts between staging and bronze RingCentral AgentTimecard tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_AgentTimecard]" with date column "login_Date" and "Bronze.[ringcentral].[RingCentral_AgentTimecard]" with date column "login_Date"
    Then A report is generated for the datewise row count comparison between two RC tables

  #AllAttempts
  Scenario: Compare row counts between staging and bronze RingCentral AllAttempts tables using separate connections
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When row counts are retrieved for source table "[ADF].[Staging].[RingCentral_AllAttempts]" and target table "Bronze.[ringcentral].[RingCentral_AllAttempts]"
    Then generate a count comparison report between the source and target tables

  #CDR
  Scenario: Compare datewise row counts between staging and bronze RingCentral CDR tables
    Given separate DB connections are established to source "prodsql2/prod" and to target layer "Bronze" in environment "fabric_prod"
    When I compare counts between the RC tables "ADF.[Staging].[RingCentral_CDR]" with date column "Start_Date" and "Bronze.[ringcentral].[RingCentral_CDR]" with date column "Start_Date"
    Then A report is generated for the datewise row count comparison between two RC tables