def get_select_query_with_column_name(table_name, column_name):
    return f"SELECT {column_name} FROM {table_name}"


def get_select_query_distinct_column_value(table_name, column_name):
    return f"SELECT DISTINCT {column_name} FROM {table_name};"


def get_select_query_row_count(table_name):
    return f"SELECT COUNT(*) FROM {table_name};"


def get_datewise_count_isolated(table_name, date_column):
    """Returns query to count records grouped by date (isolated version)."""
    return f"""
    SELECT CAST({date_column} AS DATE) AS {date_column}, COUNT(*)
    FROM {table_name}
    GROUP BY CAST({date_column} AS DATE)
    ORDER BY CAST({date_column} AS DATE)
    """


def get_datewise_count_utc_to_pst_isolated(table_name, date_column):
    """Returns query with UTC to PST conversion (isolated version, SQL Server syntax)."""
    return f"""
    SELECT CAST(CAST({date_column} AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE) AS {date_column}, 
           COUNT(*)
    FROM {table_name}
    GROUP BY CAST(CAST({date_column} AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE)
    ORDER BY CAST(CAST({date_column} AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE)
    """


def get_datewise_count(table_name, column_name):
    return f"""
    select count(*)  {column_name},
    cast(CreatedDate as date) CreatedDate
    from {table_name}
    group by cast(CreatedDate as date)
    order by cast(CreatedDate as date)
    """


def get_datewise_count_rc(table_name, date_column):
    return f"""
        SELECT CAST([{date_column}] AS DATE) AS [Date], COUNT(*) AS [Count]
        FROM {table_name}
        WHERE CAST([{date_column}] AS DATE) < CAST(getdate() AS DATE)
        GROUP BY CAST([{date_column}] AS DATE)
        ORDER BY [Date]
    """


def get_datewise_count_utc_to_pst(table_name, column_name):
    return f"""
select count(*)  {column_name},
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE) CreatedDate
from {table_name}
group by 
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE)
order by 
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE)
    """


def get_distinct_review_status_query(table_name):
    return f"SELECT DISTINCT ReviewStatus FROM {table_name};"


def get_dim_count_by_id(table_name, column_name):
    return f"""
    select count(*), {column_name}
    from {table_name}
    Group by {column_name}
    having count(*)>1
    order by {column_name}
    """


def get_count_with_leadDatekey(table_name, column_name):
    return f"""
    select count(*) as Count,{column_name}
    from {table_name}
    group by {column_name}
    order by {column_name}
    """


def get_lead_count(table_name):
    return f"""
    SELECT count(*) as Count,DateID
    FROM {table_name} DL
    join [Marketing].[dbo].[Dim_Date] DD
    on  DD.[DateDetailID]=DL.[DateDetailID_Lead]
    group by DateID
    order by DateID
    """


def get_order_count():
    return f"""
    select count(distinct OrderID),[OrderDateKey]
    from Gold.[mkt].[FactOrder] FO
    join Gold.[mkt].[DimOrder] DO
    on DO.[OrderKey]=FO.[OrderKey]
    group by [OrderDateKey]
    order by [OrderDateKey]
    """


def get_order_count_prod():
    return f"""
    SELECT count(distinct FO.OrderID),DateID
    FROM [Marketing].[dbo].[F_Order] FO
    join [Marketing].[dbo].[Dim_Date] DD
    on  DD.[DateDetailID]=FO.[DateDetailID_Order]
    Join [Marketing].[dbo].[Dim_Order] DO
    on DO.[OrderDetailID]=FO.[OrderDetailID]
    group by DateID
    order by DateID
    """


def get_workorder_count():
    return f"""
    Select count(distinct DO.WorkOrderID),LeadDateKey
    from Gold.[mkt].FactWorkOrder FO
    join Gold.[mkt].DimWorkOrder DO
    on DO.[WorkOrderKey]=FO.[WorkOrderKey]
    GROUP BY LeadDateKey
    Order by LeadDateKey
    """


def get_column_names_query(database_name, schema_name, table_name):
    """Get column names from a table."""
    return f"""
        SELECT COLUMN_NAME 
        FROM {database_name}.INFORMATION_SCHEMA.COLUMNS 
        WHERE TABLE_SCHEMA = '{schema_name}' 
        AND TABLE_NAME = '{table_name}';
    """


def get_select_data_query(database_name, schema_name, table_name, columns):
    """Select data from a table with specified columns."""
    return f"SELECT {', '.join(columns)} FROM {database_name}.{schema_name}.{table_name};"


def get_workordder_count_prod():
    return f"""
    SELECT count(workorderId), DateID
    FROM [Marketing].[dbo].F_WorkOrder FW 
    join [Marketing].[dbo].[Dim_Date] DD
    on  DD.[DateDetailID]=FW.DateDetailID
    group by DateID
    order by DateID
    """


def get_asset_count_data(table_name):
    return f"""
    select count(*) as Count,AssetID,AssetType, AssetGroup  
    from {table_name}
    Group by AssetID,AssetType, AssetGroup
    having count(*)>1
    order by AssetID,AssetType, AssetGroup 
    """


def get_dimlead_count():
    return f"""
    Select Count(*), LeadID
    from Gold.[mkt].DimLead
    group by LeadID
    having count(*)>1
    order by LeadID
    """


def get_f_orders_count():
    return f"""
    select count(distinct OrderID),[OrderDateKey]
    from Gold.[mkt].[FactOrder] FO
    join Gold.[mkt].[DimOrder] DO
    on DO.[OrderKey]=FO.[OrderKey]
    group by [OrderDateKey]
    order by [OrderDateKey]
    """


def get_f_orders_count_prod():
    return f"""
    SELECT count(distinct FO.OrderID),DateID
    FROM [Marketing].[dbo].[F_Order] FO
    join [Marketing].[dbo].[Dim_Date] DD
    on  DD.[DateDetailID]=FO.[DateDetailID_Order]
    Join [Marketing].[dbo].[Dim_Order] DO
    on DO.[OrderDetailID]=FO.[OrderDetailID]
    group by DateID
    order by DateID
    """


def get_spend_data():
    return f"""
    SELECT [SpendDateKey]
      ,SUM ([TotalLeadCost]) as [TotalLeadCost]
      ,SUM ([TotalOrderCost]) as [TotalOrderCost]
      ,SUM ([TotalInstallCost]) as [TotalInstallCost]
    FROM [Gold].[mkt].[FactSpend]
    group by [SpendDateKey]
    order by [SpendDateKey]
    """


def get_spend_data_prod():
    return f"""
    SELECT  [DateID]
      ,SUM ([TotalLeadCost]) as [TotalLeadCost]
      ,SUM ([TotalOrderCost]) as [TotalOrderCost]
      ,SUM ([TotalInstallCost]) as [TotalInstallCost]
    FROM [Marketing].[dbo].[F_Spend] DF
    join [Marketing].[dbo].[Dim_Date] DD
    on  DF.[DateDetailID]=DD.[DateDetailID]
    group by DateID 
    order by DateID
    """


def get_forecast_data():
    return f"""
    select [ForecastDateKey],
	    SUM ([ForecastAmount]) as [ForecastAmount]
    from [Gold].[mkt].[FactForecast]
    group by [ForecastDateKey]
    order by [ForecastDateKey]
    """


def get_forecast_data_prod():
    return f"""
    SELECT  [DateID]
      ,SUM ([BudgetAmount]) as [BudgetAmount]
    FROM [Marketing].[dbo].[F_Budget] DF
    join [Marketing].[dbo].[Dim_Date] DD
    on  DF.[DateDetailID]=DD.[DateDetailID]
    group by DateID 
    order by DateID
    """


def get_count_campaign_silver():
    return f"""	
    select count(*) as count,
	ISNULL(Sub_Channel__c, 'None') AS Sub_Channel__c 
	from silver.clm.SF_Campaign
	where Channel__c = 'Marketing'
	group by Sub_Channel__c
	order by Sub_Channel__c
    """


def get_count_contact_silver():
    return f"""
    select count(*) as count,
	ISNULL(Type__c, 'Unknown') AS Type__c 
	from silver.clm.[SF_Contact]
	group by Type__c
	order by Type__c
    """


def get_count_contact_silver_by_channel():
    return f"""
	select count(*) as count,
	ISNULL(Channel__c, 'Unknown') AS Channel__c 
	from silver.clm.[SF_Contact]
	group by Channel__c
	order by Channel__c
    """


def get_count_lead_silver_by_subchannel():
    return f"""
	select count(*) as count,
	ISNULL(Sub_Channel__c, 'None') AS Sub_Channel__c 
	from silver.clm.[SF_Lead]
	where CreatedDate >= '2019-12-31 23:59:59.99' and Channel__c = 'Marketing'
	group by Sub_Channel__c
	order by Sub_Channel__c
    """


def get_count_with_column_name(table_name, column_name):
    return f"""
    select count(*) as Count,{column_name}
    from {table_name}
    group by {column_name}
    order by {column_name}
    """


def get_count_with_column_name_replace_none_with_unknown(table_name, column_name):
    return f"""
    select count(*) as Count,
    ISNULL({column_name}, 'Unknown') AS {column_name}
    from {table_name}
    group by {column_name}
    order by {column_name}
    """


def get_factworkorder_source_data():
    return f"""
    SELECT [WorkOrderID]
	  ,[LeadID]
      ,cast([LeadDate] as date) [LeadDate]
      ,[AssetID]
      ,[AssetType]
      ,[ContactID]
      ,[OrderID]
    FROM [mktstage].[SFData]
    WHERE WorkOrderID IS NOT NULL
    """


def get_factworkorder_target_data():
    return f"""
    SELECT W.[WorkOrderID]
	  ,L.[LeadID]
      ,LD.[Date] as LeadDate
	  ,A.[AssetID] 
      ,A.[AssetType] 
      ,Ct.[ContactID]
      ,O.[OrderID]
  FROM [mkt].[FactWorkOrder] as F
  LEFT JOIN [mkt].[DimWorkOrder] W on F.WorkOrderKey = W.WorkOrderKey
  LEFT JOIN [mkt].[DimLead] L on F.LeadKey = L.LeadKey
  LEFT JOIN [mkt].[DimDate] LD ON F.LeadDateKey = LD.DateID
  LEFT JOIN [mkt].[DimAsset] A ON F.AssetKey = A.AssetKey
  LEFT JOIN [mkt].[DimContact] Ct on F.ContactKey = Ct.ContactKey
  LEFT JOIN [mkt].[DimOrder] O ON F.OrderKey = O.OrderKey
    """


def get_total_count(table_name):
    return f"""
   SELECT COUNT(*) AS TotalCount
   FROM {table_name};
   """


def get_factworkorder_total_count(table_name):
    return f"""
    SELECT COUNT(*) AS TotalCount
    FROM {table_name}
    WHERE WorkOrderID IS NOT NULL;
    """


def get_count_by_date(table_name, date_column, comparison_date, is_key_column=False):
    if is_key_column:
        comparison_date_key = int(comparison_date.replace("-", ""))
        return f"""
        SELECT COUNT(*) AS DateCount
        FROM {table_name}
        WHERE {date_column} = {comparison_date_key};
        """
    else:
        return f"""
        SELECT COUNT(*) AS DateCount
        FROM {table_name}
        WHERE CAST({date_column} AS DATE) = '{comparison_date}';
        """


def get_dim_transunion_response_source():
    return """
           SELECT TransUnionResponseID = T.Id,
                  RiskCode = T.Risk_Code__c,
                  Name = T.Name,
                  Description = T.Description__c,
                  Result = T.Result__c
           FROM Silver.clm.SF_TransUnionResponse AS T
           WHERE T.Id IS NOT NULL
           ORDER BY T.Id; \
           """


def get_dim_transunion_response_target():
    return """
           SELECT TransUnionResponseKey,
                  TransUnionResponseID,
                  RiskCode,
                  Name,
                  Description,
                  Result
           FROM Gold.rolka.DimTransUnionResponse D
           WHERE D._isdeleted = 0
           ORDER BY D.TransUnionResponseID; \
           """


def get_bronze_customer_query(database_name, schema_name, table_name, comparison_date):
    """Generate query to fetch Customer data from Bronze."""
    columns = [
        "TRSURDCustomerId", "ContactID", "UserID", "AccountID", "ContactType", "Deactivated",
        "TrsurdID", "TrsurdConsumerID", "IsValid_contactName", "ContactFullName", "FirstName",
        "LastName", "Phone", "IsValid_consumerAddress", "ConsumerAddress_streetAddress",
        "ConsumerAddress_streetAddressAdditionalInformation", "ConsumerAddress_city",
        "ConsumerAddress_state", "ConsumerAddress_zip5", "ServiceAddress_streetAddress",
        "ServiceAddress_streetAddressAdditionalInformation", "ServiceAddress_city",
        "ServiceAddress_state", "ServiceAddress_zip5", "IsValid_dateOfBirth", "DateOfBirth",
        "MinorDOB", "IsValid_last4SSN", "Last4SSN", "Tin", "SelfCertificationRecieved",
        "SelfCertificationDate", "ConsentReceived", "URDConsentDate", "Self_Certification",
        "URD_Consent", "IsVTSUser", "IsHearingUser", "IncarceratedIndividual", "HasSSNWaiver",
        "ServiceType", "ServiceID", "InstitutionalId", "HasWaiver", "URDConsentPDF",
        "SelfCertificationPDF", "RolkaConsumerId", "CustomerRegistrationAPIPayload",
        "CustomerRegistrationAPIResponse", "CustomerUpdateAPIPayload", "CustomerUpdateAPIResponse",
        "TRSURDProcessStatusId", "BatchId", "BatchGroupId", "DateCreated", "LastUpdated",
        "AlertCodes", "UrdID", "IID", "DeactivatedDate", "DeactivationReason", "IDVStatus",
        "RolkaRegistrationStatus", "RolkaConsumerUpdateId", "ServiceLineId", "RolkaConsumerUpdateStatus",
        "HasUploadDocs", "RegistrationReviewStatus", "RegistrationReviewResults",
        "RegistrationSubmissionDate", "RejectionCategory", "RejectionReason", "RegistrationAccepted",
        "RejectionDescription"
    ]
    query = f"""
    SELECT {', '.join(columns)}
    FROM [{schema_name}].[{table_name}]
    WHERE CAST(DateCreated AS DATE) = '{comparison_date}';
    """
    return query, columns


def get_silver_customer_query(database_name, schema_name, table_name, comparison_date):
    """Generate query to fetch Customer data from Silver."""
    columns = [
        "TRSURDCustomerId", "ContactID", "UserID", "AccountID", "ContactType", "Deactivated",
        "TrsurdID", "TrsurdConsumerID", "IsValid_contactName", "ContactFullName", "FirstName",
        "LastName", "Phone", "IsValid_consumerAddress", "ConsumerAddress_streetAddress",
        "ConsumerAddress_streetAddressAdditionalInformation", "ConsumerAddress_city",
        "ConsumerAddress_state", "ConsumerAddress_zip5", "ServiceAddress_streetAddress",
        "ServiceAddress_streetAddressAdditionalInformation", "ServiceAddress_city",
        "ServiceAddress_state", "ServiceAddress_zip5", "IsValid_dateOfBirth", "DateOfBirth",
        "MinorDOB", "IsValid_last4SSN", "Last4SSN", "Tin", "SelfCertificationRecieved",
        "SelfCertificationDate", "ConsentReceived", "URDConsentDate", "Self_Certification",
        "URD_Consent", "IsVTSUser", "IsHearingUser", "IncarceratedIndividual", "HasSSNWaiver",
        "ServiceType", "ServiceID", "InstitutionalId", "HasWaiver", "URDConsentPDF",
        "SelfCertificationPDF", "RolkaConsumerId", "CustomerRegistrationAPIPayload",
        "CustomerRegistrationAPIResponse", "CustomerUpdateAPIPayload", "CustomerUpdateAPIResponse",
        "TRSURDProcessStatusId", "BatchId", "BatchGroupId", "DateCreated", "LastUpdated",
        "AlertCodes", "UrdID", "IID", "DeactivatedDate", "DeactivationReason", "IDVStatus",
        "RolkaRegistrationStatus", "RolkaConsumerUpdateId", "ServiceLineId", "RolkaConsumerUpdateStatus",
        "HasUploadDocs", "RegistrationReviewStatus", "RegistrationReviewResults",
        "RegistrationSubmissionDate", "RejectionCategory", "RejectionReason", "RegistrationAccepted",
        "RejectionDescription"
    ]
    query = f"""
    SELECT {', '.join(columns)}
    FROM [{schema_name}].[{table_name}]
    WHERE CAST(DateCreated AS DATE) = '{comparison_date}' AND _deleted = 0;
    """
    return query, columns


def get_dim_product_source_query():
    """Get DimProduct source data from Silver.clm.SF_Product2"""
    return """
           SELECT ProductID = P.Id,
                  ProductCode = P.ProductCode,
                  Name = P.Name,
                  Description = P.Description,
                  DeviceTypeCode = P.CCWS_Device_Type_Code__c
           FROM Silver.clm.SF_Product2 AS P
           WHERE P.Id IS NOT NULL; \
           """


def get_dim_product_target_query():
    """Get DimProduct target data from Gold.rolka.DimProduct"""
    return """
           SELECT ProductKey,
                  ProductID,
                  ProductCode,
                  Name,
                  Description,
                  DeviceTypeCode
           FROM Gold.rolka.DimProduct
           WHERE _isdeleted = 0; \
           """


def get_dim_document_type_source_query():
    """Get DimDocumentType source data from Silver.clm.SF_CustomerDocument"""
    return """
           SELECT DISTINCT DocumentType = CASE
                                              WHEN D.Document_Type__c IN ('Self Certification', 'Self-Certification')
                                                  THEN 'Self Certification'
                                              ELSE ISNULL(D.Document_Type__c, 'Unknown')
               END
           FROM Silver.clm.SF_CustomerDocument AS D
           WHERE D.Document_Type__c IS NOT NULL; \
           """


def get_dim_document_type_target_query():
    """Get DimDocumentType target data from Gold.rolka.DimDocumentType"""
    return """
           SELECT DocumentTypeKey,
                  DocumentType
           FROM Gold.rolka.DimDocumentType
           WHERE _isdeleted = 0; \
           """


def get_rolka_event_query(database_name, schema_name, table_name, conn, cursor):
    """Generate SQL query for fetching RolkaEvent data from Bronze, Silver, or Gold table."""
    # Columns for Bronze & Silver
    standard_columns = ["EventId", "Event"]

    # Columns for Gold (uses EventKey instead of EventId)
    gold_columns = ["EventKey", "Event"]

    # Choose correct columns based on the database
    required_columns = gold_columns if database_name == "Gold" else standard_columns

    # Fetch actual column names from the database
    query_columns = f"""
        SELECT COLUMN_NAME 
        FROM {database_name}.INFORMATION_SCHEMA.COLUMNS 
        WHERE TABLE_SCHEMA = '{schema_name}' 
        AND TABLE_NAME = '{table_name}';
    """
    cursor.execute(query_columns)
    available_columns = [row[0] for row in cursor.fetchall()]

    # Prepare selected columns list
    selected_columns = []
    for col in required_columns:
        if col in available_columns:
            selected_columns.append(col)
        else:
            print(
                f"⚠️ Warning: Column `{col}` is missing in `{database_name}.{schema_name}.{table_name}`, filling with NULL")
            selected_columns.append(f"NULL AS {col}")  # Fill missing columns with NULL

    # Construct SQL query
    query = f"SELECT {', '.join(selected_columns)} FROM {database_name}.{schema_name}.{table_name};"

    return query, required_columns


def get_document_query(database_name, schema_name, table_name, conn, cursor, comparison_date):
    """Generate SQL query for fetching Document data from Bronze or Silver table."""
    document_columns = [
        "TRSURDDocumentId", "TRSURDCustomerId", "DocumentName", "DocumentPath", "isMerged",
        "DocumentData", "CreatedDate"
    ]

    query_columns = f"""
        SELECT COLUMN_NAME 
        FROM {database_name}.INFORMATION_SCHEMA.COLUMNS 
        WHERE TABLE_SCHEMA = '{schema_name}' 
        AND TABLE_NAME = '{table_name}';
    """
    cursor.execute(query_columns)
    available_columns = [row[0] for row in cursor.fetchall()]

    selected_columns = []
    for col in document_columns:
        if col in available_columns:
            selected_columns.append(col)
        else:
            print(
                f"⚠️ Warning: Column `{col}` is missing in `{database_name}.{schema_name}.{table_name}`, filling with NULL")
            selected_columns.append(f"NULL AS {col}")

    query = f"""
    SELECT {', '.join(selected_columns)}
    FROM {database_name}.{schema_name}.{table_name}
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'{' AND _deleted = 0' if database_name == 'Silver' else ''};
    """
    return query, document_columns


def get_dim_document_status_source_query():
    """Get DimDocumentStatus source data from Silver.clm.SF_CustomerDocument"""
    return """
           SELECT DISTINCT DocumentStatus = D.Status__c
           FROM Silver.clm.SF_CustomerDocument AS D
           WHERE D.Status__c IS NOT NULL; \
           """


def get_dim_document_status_target_query():
    """Get DimDocumentStatus target data from Gold.rolka.DimDocumentStatus"""
    return """
           SELECT DocumentStatusKey,
                  DocumentStatus
           FROM Gold.rolka.DimDocumentStatus
           WHERE _isdeleted = 0; \
           """


def get_dim_contact_source_query():
    """Get DimContact source data from Silver.clm.SF_Contact"""
    return """
           WITH contact AS (SELECT ContactID = C.Id,
                                   UserID = ISNULL(C.CB_userID__c, 'Unknown'),
                                   Active = CASE WHEN C.Active__c = 'True' THEN 'Active' ELSE 'Inactive' END,
                                   Certified =
                                   CASE WHEN C.Certified__c = 'True' THEN 'Certified' ELSE 'Not Certified' END,
                                   PostalCode = ISNULL(C.MailingPostalCode, 'Unknown'),
                                   Segment = ISNULL(C.Customer_Segmentation__c, 'Unknown'),
                                   Qualified =
                                   CASE WHEN C.Qualified__c = 'True' THEN 'Qualified' ELSE 'Not Qualified' END,
              [Type] = ISNULL(C.Type__c
              , 'Unknown')
              , Deactivated = CASE WHEN C.Deactivated__c = 'True' THEN 'Deactivatied' ELSE 'Not Deactivated'
           END
           ,
            DeactivationReason = ISNULL(C.Deactivation_Reason__c, 'None'),
            DeactivationDate = CAST(C.Deactivated_Date__c AS DATE),
            Tier = CASE 
                WHEN C.Total_Lifetime_Billable_Mins__c <= PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY C.Total_Lifetime_Billable_Mins__c) OVER() THEN '0%-25%'
                WHEN C.Total_Lifetime_Billable_Mins__c <= PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY C.Total_Lifetime_Billable_Mins__c) OVER() THEN '25%-50%'
                WHEN C.Total_Lifetime_Billable_Mins__c <= PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY C.Total_Lifetime_Billable_Mins__c) OVER() THEN '50%-75%'
                ELSE '75-100%'
           END
           ,
            ROW_NUMBER() OVER (PARTITION BY C.Id ORDER BY C.CreatedDate DESC) AS RANK_ROW
        FROM Silver.clm.SF_Contact AS C
        WHERE C.Id IS NOT NULL
    )
           SELECT ContactID,
                  UserID,
                  Active,
                  Certified,
                  PostalCode,
                  Segment,
                  Qualified, [Type], Deactivated, DeactivationReason, DeactivationDate, Tier
           FROM contact
           WHERE RANK_ROW = 1; \
           """


def get_dim_contact_target_query():
    """Get DimContact target data from Gold.rolka.DimContact"""
    return """
           SELECT ContactKey,
                  ContactID,
                  UserID,
                  Active,
                  Certified,
                  PostalCode,
                  Segment,
                  Qualified, [Type], Deactivated, DeactivationReason, DeactivationDate, Tier
           FROM Gold.rolka.DimContact
           WHERE _isdeleted = 0; \
           """


def get_dim_asset_source_query():
    """Get DimAsset source data from Silver.clm.SF_Asset"""
    return """
           WITH SourceData AS (SELECT DISTINCT ProductDescription
                               FROM silver.clm.SF_Asset
                               WHERE ProductDescription IS NOT NULL)
           SELECT *
           FROM SourceData; \
           """


def get_dim_asset_target_query():
    """Get DimAsset target data from Gold.rolka.DimAsset"""
    return """
           SELECT AssetKey,
                  ProductDescription,
                  _watermark,
                  _isdeleted,
                  _auditstarteventkey
           FROM rolka.DimAsset \
           """


def get_idv_status_query(database_name, schema_name, table_name, conn, cursor):
    """Generate SQL query for fetching IDVStatus data from Bronze, Silver, or Gold table."""
    # Columns for comparison
    required_columns = ["IDVStatusId", "IDVStatus"]

    # Fetch actual column names from the database
    query_columns = f"""
        SELECT COLUMN_NAME 
        FROM {database_name}.INFORMATION_SCHEMA.COLUMNS 
        WHERE TABLE_SCHEMA = '{schema_name}' 
        AND TABLE_NAME = '{table_name}';
    """
    cursor.execute(query_columns)
    available_columns = [row[0] for row in cursor.fetchall()]

    # Prepare selected columns list
    selected_columns = [col for col in required_columns if col in available_columns]

    # Construct SQL query
    query = f"SELECT {', '.join(selected_columns)} FROM {database_name}.{schema_name}.{table_name};"

    return query, required_columns


def get_fact_lead_source_query(comparison_date):
    """Get FactLead source data from [mktstage].[SFData] for a specific date"""
    return f"""
    SELECT LeadID, LeadDate, LeadCampaign, ContactID
    FROM [mktstage].[SFData] S
    WHERE S.LeadDate = '{comparison_date}' AND S._isdeleted IS NULL;
    """


def get_fact_lead_target_query(comparison_date_key):
    """Get FactLead target data from [mkt].[FactLead] and related tables for a specific date key"""
    return f"""
    SELECT L.LeadID, D.[Date] AS LeadDateKey, CA.CampaignID AS CampaignKey, CO.ContactID AS ContactKey
    FROM [mkt].[FactLead] F
    LEFT JOIN [mkt].[DimLead] L ON F.LeadKey = L.LeadKey
    LEFT JOIN [mkt].[DimDate] D ON F.LeadDateKey = D.DateID
    LEFT JOIN [mkt].[DimCampaign] CA ON F.CampaignKey = CA.CampaignKey
    LEFT JOIN [mkt].[DimContact] CO ON F.ContactKey = CO.ContactKey
    WHERE F.LeadDateKey = {comparison_date_key} AND F._isdeleted = 0;
    """


def get_mkt_dim_asset_source_query():
    """Get Asset source data from mktstage.SFData"""
    return """
           WITH SourceData AS (SELECT DISTINCT AssetID,
                                               AssetType,
                                               CASE
                                                   WHEN ISNULL(SF_ProductName, '') IN
                                                        ('Thor B Ensemble', 'CC Blue Phone', 'Clarity Phone Thor A')
                                                       THEN 'Home'
                                                   WHEN ISNULL(SF_ProductName, '') NOT IN
                                                        ('', 'Thor B Ensemble', 'CC Blue Phone', 'Clarity Phone Thor A')
                                                       THEN 'Mobile'
                                                   ELSE 'WHAT AM I?'
                                                   END         AS AssetGroup,
                                               AssetPairedDate AS PairedDate
                               FROM mktstage.SFData
                               WHERE AssetID IS NOT NULL)
           SELECT *
           FROM SourceData; \
           """


def get_mkt_dim_asset_target_query():
    """Get Asset target data from mkt.DimAsset"""
    return """
           SELECT AssetID,
                  AssetType,
                  AssetGroup,
                  PairedDate,
                  _watermark,
                  _isdeleted,
                  _auditstarteventkey
           FROM mkt.DimAsset
           WHERE _isdeleted = 0 -- Only active records                            \
           """


def get_dim_asset_group_source_query():
    """Get AssetGroup source data from mkt.DimAsset"""
    return """
           SELECT DISTINCT AssetGroupName = a.AssetGroup,
                           AssetGroup = CASE
                                            WHEN a.AssetGroup = 'Home' THEN 'Home Phone'
                                            WHEN a.AssetGroup = 'Mobile' THEN 'Mobile'
                                            ELSE 'Unknown'
                               END
           FROM mkt.DimAsset a
           WHERE a.AssetGroup IS NOT NULL; \
           """


def get_dim_asset_group_target_query():
    """Get AssetGroup target data from mkt.DimAssetGroup"""
    return """
           SELECT AssetGroupKey,
                  AssetGroupName,
                  AssetGroup
           FROM mkt.DimAssetGroup
           WHERE _isdeleted = 0; \
           """


def get_dim_agent_source_query():
    """Get DimAgent source data from Silver.clm.SF_CustomerDocument and Silver.clm.SF_User"""
    return """
           SELECT DISTINCT cd.LastModifiedById AS AgentID,
                           u.Name,
                           u.IsActive,
                           u.Email,
                           COUNT(cd.Id)        AS DocumentsModifiedCount
           FROM Silver.clm.SF_CustomerDocument AS cd
                    LEFT JOIN Silver.clm.SF_User AS u ON cd.LastModifiedById = u.Id
           WHERE cd.LastModifiedById IS NOT NULL
           GROUP BY cd.LastModifiedById, u.Name, u.IsActive, u.Email \
           """


def get_dim_agent_target_query():
    """Get DimAgent target data from Gold.rolka.DimAgent"""
    return """
           SELECT AgentKey,
                  AgentID,
                  Name,
                  _watermark AS LastLoadDate,
                  _isdeleted AS IsDeleted
           FROM rolka.DimAgent
           WHERE AgentKey <> -1 -- Exclude unknown record                            \
           """


def get_fact_lead_source_query(comparison_date):
    """Get FactLead source data from [mktstage].[SFData] for a specific date"""
    return f"""
    SELECT LeadID, LeadDate, LeadCampaign, ContactID
    FROM [mktstage].[SFData] S
    WHERE S.LeadDate = '{comparison_date}' AND S._isdeleted IS NULL;
    """


def get_fact_lead_target_query(comparison_date_key):
    """Get FactLead target data from [mkt].[FactLead] and related tables for a specific date key"""
    return f"""
    SELECT L.LeadID, D.[Date] AS LeadDateKey, CA.CampaignID AS CampaignKey, CO.ContactID AS ContactKey
    FROM [mkt].[FactLead] F
    LEFT JOIN [mkt].[DimLead] L ON F.LeadKey = L.LeadKey
    LEFT JOIN [mkt].[DimDate] D ON F.LeadDateKey = D.DateID
    LEFT JOIN [mkt].[DimCampaign] CA ON F.CampaignKey = CA.CampaignKey
    LEFT JOIN [mkt].[DimContact] CO ON F.ContactKey = CO.ContactKey
    WHERE F.LeadDateKey = {comparison_date_key} AND F._isdeleted = 0;
    """


def get_fact_document_contact_keys_query(limit=10, date_key=None):
    """Get ContactKeys from rolka.FactDocument with an optional limit and date filter."""
    where_clause = f"WHERE DateKey = {date_key}" if date_key else ""

    # If limit is None, don't use TOP clause to return all records
    if limit is None:
        return f"""
            SELECT DISTINCT ContactKey  
            FROM rolka.FactDocument
            {where_clause};
        """
    else:
        return f"""
            SELECT DISTINCT TOP {limit} ContactKey  
            FROM rolka.FactDocument
            {where_clause};
        """


def get_fact_document_target_query(date_key=None):
    """Get FactDocument data from rolka.FactDocument with an optional date filter."""
    where_clause = f"WHERE DateKey = {date_key}" if date_key else ""
    return f"""
        SELECT
            ContactKey,
            AgentKey AS AgentKey_Target,
            DateKey AS DateKey_Target,
            DocumentTypeKey AS DocumentTypeKey_Target,
            StatusKey AS StatusKey_Target
        FROM rolka.FactDocument
        {where_clause};
    """


def get_fact_document_source_query(date_key=None):
    """Get source data for FactDocument comparison with an optional date filter."""
    date_filter = f"AND TRY_CONVERT(VARCHAR(8), SCD.[Approval_DateTime__c], 112) = '{date_key}'" if date_key else ""
    return f"""
        SELECT
            DC.ContactKey,
            DA.AgentKey AS AgentKey_Source,
            DD.DateID AS DateKey_Source,
            DT.DocumentTypeKey AS DocumentTypeKey_Source,
            DS.DocumentStatusKey AS StatusKey_Source
        FROM rolka.DimContact AS DC
        RIGHT JOIN silver.clm.SF_CustomerDocument AS SCD ON SCD.Contact__c = DC.ContactID
        LEFT JOIN rolka.DimAgent AS DA ON DA.AgentID = SCD.LastModifiedById
        LEFT JOIN rolka.DimDocumentType AS DT ON DT.DocumentType = SCD.Document_Type__c
        LEFT JOIN common.DimDate AS DD ON TRY_CONVERT(VARCHAR(8), SCD.[Approval_DateTime__c], 112) = DD.DateID
        LEFT JOIN rolka.DimDocumentStatus AS DS ON DS.DocumentStatus = SCD.Status__c
        WHERE SCD.Contact__c IS NOT NULL
        {date_filter};
    """


def get_fact_registration_contact_keys_query(limit=10, date_key=None):
    """Get ContactKeys from rolka.FactRegistration with an optional limit and date filter."""
    where_clause = f"WHERE DateKey = {date_key}" if date_key else ""

    # If limit is None, don't use TOP clause to return all records
    if limit is None:
        return f"""
            SELECT DISTINCT ContactKey  
            FROM rolka.FactRegistration
            {where_clause};
        """
    else:
        return f"""
            SELECT DISTINCT TOP {limit} ContactKey  
            FROM rolka.FactRegistration
            {where_clause};
        """


def get_fact_registration_target_query(date_key=None):
    """Get FactRegistration data from rolka.FactRegistration with an optional date filter."""
    where_clause = f"WHERE DateKey = {date_key}" if date_key else ""
    return f"""
        SELECT
            ContactKey,
            AssetKey AS AssetKey_Target,
            DateKey AS DateKey_Target,
            EventKey AS EventKey_Target,
            RolkaReviewStatusKey AS RolkaReviewStatusKey_Target,
            RolkaIDVStatusKey AS RolkaIDVStatusKey_Target,
            AgentKey AS AgentKey_Target,
            RolkaResponseKey AS RolkaResponseKey_Target
        FROM rolka.FactRegistration
        {where_clause};
    """


def get_fact_registration_source_query(date_key=None):
    """Get source data for FactRegistration comparison with an optional date filter."""
    date_filter = f"AND CONVERT(VARCHAR(8), TA.[ExecutedDateTime], 112) = '{date_key}'" if date_key else ""
    return f"""
        SELECT
            DC.ContactKey,
            DAS.AssetKey AS AssetKey_Source,
            DD.DateID AS DateKey_Source,
            DE.EventKey AS EventKey_Source,
            DRS.ReviewStatusKey AS RolkaReviewStatusKey_Source,
            DIDV.IDVStatusKey AS RolkaIDVStatusKey_Source,
            DA.AgentKey AS AgentKey_Source,
            DR.ResponseKey AS RolkaResponseKey_Source
        FROM rolka.DimContact AS DC
        LEFT JOIN silver.clm.SF_Asset AS SA ON SA.ContactId = DC.ContactID
        LEFT JOIN silver.clm.SF_Contact AS SC ON SC.Id = DC.ContactID
        LEFT JOIN silver.clm.TRSURD_Customer AS TC ON TC.ContactID = DC.ContactID
        LEFT JOIN rolkastage.AuditEvents AS TA ON TA.ContactID = DC.ContactID
        LEFT JOIN rolka.DimRolkaReviewStatus AS DRS ON DRS.[ReviewStatus] = TA.RolkaStatus
        LEFT JOIN rolka.DimRolkaIDVStatus AS DIDV ON DIDV.IDVStatus = TC.IDVStatus
        LEFT JOIN rolka.DimEvent AS DE ON DE.Event = TA.EventName
        LEFT JOIN common.DimDate AS DD ON CONVERT(VARCHAR(8), TA.[ExecutedDateTime], 112) = DD.DateID
        LEFT JOIN silver.clm.SF_CustomerDocument AS SCD ON SCD.Contact__c = DC.ContactID
        LEFT JOIN rolka.DimAgent AS DA ON DA.AgentID = SCD.LastModifiedById
        LEFT JOIN rolka.DimAsset AS DAS ON DAS.ProductDescription = SA.ProductDescription
        LEFT JOIN rolka.DimRolkaResponse AS DR ON DR.DocumentType = NULLIF(TC.RejectionCategory, '') AND DR.RejectionNote = NULLIF(TC.RejectionReason, '')
        WHERE DC.ContactID IS NOT NULL
        {date_filter};
    """


def get_fact_usage_contact_keys_query(limit=10, date_key=None):
    """Get ContactKeys from rolka.FactUsage with an optional limit and date filter."""
    where_clause = f"WHERE F.DateKey = {date_key}" if date_key else ""

    # If limit is None, don't use TOP clause to return all records
    if limit is None:
        return f"""
            SELECT DISTINCT C.ContactKey  
            FROM rolka.DimContact AS C
            JOIN rolka.FactUsage AS F ON C.ContactKey = F.ContactKey
            {where_clause};
        """
    else:
        return f"""
            SELECT DISTINCT TOP {limit} C.ContactKey  
            FROM rolka.DimContact AS C
            JOIN rolka.FactUsage AS F ON C.ContactKey = F.ContactKey
            {where_clause};
        """


def get_fact_usage_target_query(date_key=None):
    """Get FactUsage data from rolka.FactUsage with an optional date filter."""
    where_clause = f"WHERE DateKey = {date_key}" if date_key else ""
    return f"""
        SELECT
            ContactKey,
            ProductKey AS ProductKey_Target,
            DateKey AS DateKey_Target,
            LifetimeBillableMins AS LifetimeBillableMins_Target,
            TotalLifetimeBillableMins AS TotalLifetimeBillableMins_Target
        FROM rolka.FactUsage
        {where_clause};
    """


def get_fact_usage_source_query(date_key=None):
    """Get source data for FactUsage comparison with an optional date filter."""
    where_clause = f"WHERE CONVERT(VARCHAR(8), A.InstallDate, 112) = '{date_key}'" if date_key else ""
    return f"""
        SELECT
            C.ContactKey,
            A.Product2Id,
            P.ProductKey AS ProductKey_Source,
            CONVERT(VARCHAR(8), A.InstallDate, 112) AS SourceDateKey,
            D.DateID,
            SC.Lifetime_Billable_Mins__c AS LifetimeBillableMins_Source,
            SC.Total_Lifetime_Billable_Mins__c AS TotalLifetimeBillableMins_Source
        FROM rolka.DimContact AS C
        LEFT JOIN silver.clm.SF_Asset AS A ON A.ContactId = C.ContactID
        LEFT JOIN silver.clm.SF_Contact AS SC ON SC.Id = C.ContactID
        LEFT JOIN rolka.DimProduct AS P ON A.Product2Id = P.ProductID
        LEFT JOIN common.DimDate AS D ON CONVERT(VARCHAR(8), A.InstallDate, 112) = D.DateID
        {where_clause};
    """


def get_process_status_query(database_name, schema_name, table_name, conn, cursor):
    """Generate SQL query for fetching ProcessStatus data from Bronze or Silver table."""
    standard_columns = ["TRSURDProcessStatusId", "ProcessStatus"]
    silver_columns = ["TRSURDProcessStatusId", "ProcessStatus", "_auditstarteventKey", "_watermark", "_deleted",
                      "CreateDate", "ModifyDate"]
    required_columns = standard_columns if database_name == "Bronze" else silver_columns

    # Fetch the actual column names from the database
    query_columns = f"""
        SELECT COLUMN_NAME 
        FROM {database_name}.INFORMATION_SCHEMA.COLUMNS 
        WHERE TABLE_SCHEMA = '{schema_name}' 
        AND TABLE_NAME = '{table_name}';
    """
    cursor.execute(query_columns)
    available_columns = [row[0] for row in cursor.fetchall()]

    selected_columns = []
    for col in required_columns:
        if col in available_columns:
            selected_columns.append(col)
        else:
            print(
                f"⚠️ Warning: Column `{col}` is missing in `{database_name}.{schema_name}.{table_name}`, filling with NULL")
            selected_columns.append(f"NULL AS {col}")

    # Construct SQL query
    return f"SELECT {', '.join(selected_columns)} FROM {database_name}.{schema_name}.{table_name};", required_columns


def get_mkt_dim_campaign_source_query():
    """Get Campaign source data from Silver.clm.SF_Campaign with transformations"""
    return """
           SELECT CampaignID = A.Id,
                  CampaignName = ISNULL(A.[Name] + ' (' + REPLACE(REPLACE(REPLACE(SUBSTRING(
                                                                                          REPLACE(A.[Description], 'None', 'No Description'),
                                                                                          1, 231), CHAR(9),
                                                                                  ' '), CHAR(13), ' '), CHAR(10), ' ') +
                                        ')', A.[Name] + ' (None)'),
                  CampaignDescription = ISNULL(A.[Description], 'None'),
                  SubChannel = ISNULL(A.Sub_Channel__c, 'None'),
                  Type = ISNULL(A.[Type], 'None'),
                  SocialMedia = ISNULL(A.Social_Media_Platform__c, 'None'),
                  IsActive = ISNULL(A.IsActive, 'False'),
                  StartDate = ISNULL(A.StartDate, '1901-01-01'),
                  EndDate = ISNULL(A.EndDate, '2050-12-31'),
                  MarketingChannel = (
                      CASE
                          WHEN UPPER(A.Social_Media_Platform__c) = 'BING' THEN 'Bing'
                          WHEN UPPER(A.Social_Media_Platform__c) = 'GOOGLE' THEN 'Google'
                          WHEN UPPER(A.Social_Media_Platform__c) = 'FACEBOOK' THEN 'Facebook'
                          WHEN UPPER(A.Sub_Channel__c) = 'TRADITIONAL' THEN 'Traditional'
                          WHEN UPPER(A.[Type]) = 'CCTV' THEN 'CCTV'
                          WHEN UPPER(A.Sub_Channel__c) = 'TV' AND A.[Type] = '3rd Party' THEN '3rd Party TV'
                          ELSE 'Other'
                          END
                      ),
                  MarketingSubChannel = (
                      CASE
                          WHEN UPPER(A.Social_Media_Platform__c) <> 'FACEBOOK' THEN 'None'
                          WHEN UPPER(A.Social_Media_Platform__c) = 'FACEBOOK'
                              AND (UPPER(A.[Type]) = 'CHAT' OR UPPER(A.[Name]) LIKE '%CAPTIONS.COM%')
                              THEN 'Captions.com'
                          WHEN UPPER(A.Social_Media_Platform__c) = 'FACEBOOK'
                              AND UPPER(A.[Type]) IN ('FORM FILL', 'WEBSITE')
                              AND UPPER(A.[Name]) NOT LIKE '%INSTAPAGE%'
                              AND UPPER(A.[Name]) NOT LIKE '%QUALITY%' THEN 'Lead Ads'
                          WHEN UPPER(A.Social_Media_Platform__c) = 'FACEBOOK'
                              AND UPPER(A.[Name]) LIKE '%FACEBOOK LEAD ADS- CLICK TO CALL%' THEN 'Lead Ads'
                          WHEN UPPER(A.Social_Media_Platform__c) = 'FACEBOOK'
                              AND UPPER(A.[Type]) IN ('FORM FILL', 'WEBSITE')
                              AND UPPER(A.[Name]) NOT LIKE '%INSTAPAGE%'
                              AND UPPER(A.[Name]) LIKE '%QUALITY%' THEN 'Quality Lead Ads'
                          ELSE 'Other'
                          END
                      ),
                  StationType = ISNULL(CAST(A.[Station_Type__c] AS VARCHAR(255)), 'None')
           FROM Silver.clm.SF_Campaign AS A
           WHERE A.Channel__c = 'Marketing'
             AND A.Id IS NOT NULL; \
           """


def get_mkt_dim_campaign_target_query():
    """Get Campaign target data from mkt.DimCampaign"""
    return """
           SELECT CampaignID,
                  CampaignName,
                  CampaignDescription,
                  SubChannel,
                  CampaignType,
                  SocialMedia,
                  IsActive,
                  StartDate,
                  EndDate,
                  MarketingChannel,
                  MarketingSubChannel,
                  StationType
           FROM mkt.DimCampaign
           WHERE _isdeleted = 0 -- Only active records                          \
           """


def get_mkt_dim_contact_source_query():
    """Get Contact source data from Silver.clm.SF_Contact, Silver.clm.SF_Lead, and mktstage.SFData"""
    return """
           WITH StateLookup AS (SELECT 'AL' AS code, 'ALABAMA' AS name
                                UNION ALL
                                SELECT 'AK', 'ALASKA'
                                UNION ALL
                                SELECT 'AS', 'AMERICAN SAMOA'
                                UNION ALL
                                SELECT 'AZ', 'ARIZONA'
                                UNION ALL
                                SELECT 'AR', 'ARKANSAS'
                                UNION ALL
                                SELECT 'CA', 'CALIFORNIA'
                                UNION ALL
                                SELECT 'CO', 'COLORADO'
                                UNION ALL
                                SELECT 'CT', 'CONNECTICUT'
                                UNION ALL
                                SELECT 'DE', 'DELAWARE'
                                UNION ALL
                                SELECT 'DC', 'DISTRICT OF COLUMBIA'
                                UNION ALL
                                SELECT 'FL', 'FLORIDA'
                                UNION ALL
                                SELECT 'GA', 'GEORGIA'
                                UNION ALL
                                SELECT 'GU', 'GUAM'
                                UNION ALL
                                SELECT 'HI', 'HAWAII'
                                UNION ALL
                                SELECT 'ID', 'IDAHO'
                                UNION ALL
                                SELECT 'IL', 'ILLINOIS'
                                UNION ALL
                                SELECT 'IN', 'INDIANA'
                                UNION ALL
                                SELECT 'IA', 'IOWA'
                                UNION ALL
                                SELECT 'KS', 'KANSAS'
                                UNION ALL
                                SELECT 'KY', 'KENTUCKY'
                                UNION ALL
                                SELECT 'LA', 'LOUISIANA'
                                UNION ALL
                                SELECT 'ME', 'MAINE'
                                UNION ALL
                                SELECT 'MD', 'MARYLAND'
                                UNION ALL
                                SELECT 'MA', 'MASSACHUSETTS'
                                UNION ALL
                                SELECT 'MI', 'MICHIGAN'
                                UNION ALL
                                SELECT 'MN', 'MINNESOTA'
                                UNION ALL
                                SELECT 'MS', 'MISSISSIPPI'
                                UNION ALL
                                SELECT 'MO', 'MISSOURI'
                                UNION ALL
                                SELECT 'MT', 'MONTANA'
                                UNION ALL
                                SELECT 'NE', 'NEBRASKA'
                                UNION ALL
                                SELECT 'NV', 'NEVADA'
                                UNION ALL
                                SELECT 'NH', 'NEW HAMPSHIRE'
                                UNION ALL
                                SELECT 'NJ', 'NEW JERSEY'
                                UNION ALL
                                SELECT 'NM', 'NEW MEXICO'
                                UNION ALL
                                SELECT 'NY', 'NEW YORK'
                                UNION ALL
                                SELECT 'NC', 'NORTH CAROLINA'
                                UNION ALL
                                SELECT 'ND', 'NORTH DAKOTA'
                                UNION ALL
                                SELECT 'MP', 'NORTHERN MARIANA IS'
                                UNION ALL
                                SELECT 'OH', 'OHIO'
                                UNION ALL
                                SELECT 'OK', 'OKLAHOMA'
                                UNION ALL
                                SELECT 'OR', 'OREGON'
                                UNION ALL
                                SELECT 'PA', 'PENNSYLVANIA'
                                UNION ALL
                                SELECT 'PR', 'PUERTO RICO'
                                UNION ALL
                                SELECT 'RI', 'RHODE ISLAND'
                                UNION ALL
                                SELECT 'SC', 'SOUTH CAROLINA'
                                UNION ALL
                                SELECT 'SD', 'SOUTH DAKOTA'
                                UNION ALL
                                SELECT 'TN', 'TENNESSEE'
                                UNION ALL
                                SELECT 'TX', 'TEXAS'
                                UNION ALL
                                SELECT 'UT', 'UTAH'
                                UNION ALL
                                SELECT 'VT', 'VERMONT'
                                UNION ALL
                                SELECT 'VA', 'VIRGINIA'
                                UNION ALL
                                SELECT 'VI', 'VIRGIN ISLANDS'
                                UNION ALL
                                SELECT 'WA', 'WASHINGTON'
                                UNION ALL
                                SELECT 'WV', 'WEST VIRGINIA'
                                UNION ALL
                                SELECT 'WI', 'WISCONSIN'
                                UNION ALL
                                SELECT 'WY', 'WYOMING'
                                UNION ALL
                                SELECT '', 'NO STATE'),
                Contact AS (SELECT UserID = ISNULL(C.CB_userID__c, 'Unknown'),
                                   ContactID = C.Id,
                                   Active = (CASE WHEN C.Active__c = 'True' THEN 'Active' ELSE 'Inactive' END),
                                   Certified =
                                   (CASE WHEN C.Certified__c = 'True' THEN 'Certified' ELSE 'Not Certified' END),
                                   PostalCode = ISNULL(C.MailingPostalCode, 'Unknown'),
               [State] = ISNULL(NULLIF (SL.name, '--None--'), 'Unknown'), Qualified = (CASE WHEN C.Qualified__c = 'True' THEN 'Qualified' ELSE 'Not Qualified' END), [Type] = ISNULL(C.Type__c, 'Unknown'), Deactivated = (CASE WHEN C.Deactivated__c = 'True' THEN 'Deactivatied' ELSE 'Not Deactivated' END), DeactivationReason = ISNULL(C.Deactivation_Reason__c, 'None'), DeactivationDate = CAST (C.Deactivated_Date__c AS DATE), PCAOccurance = ISNULL(CSD.ContactPCAOccurance, 0), PCADate = CSD.ContactPCADate, Channel = ISNULL(C.Channel__c, 'Unknown'), ROW_NUMBER() OVER (
               PARTITION BY C.Id
               ORDER BY L.CreatedDate DESC
               ) AS RANK_ROW
           FROM Silver.clm.SF_Contact AS C
               LEFT JOIN Silver.clm.SF_Lead AS L
           ON L.ConvertedContactId = C.Id AND L.Channel__c = 'Marketing'
               LEFT JOIN mktstage.SFData AS CSD
               ON L.Id = CSD.LeadID
               LEFT JOIN StateLookup AS SL
               ON UPPER (C.MailingState) = SL.code
           WHERE C.Id IS NOT NULL
               )
           SELECT ContactID,
                  UserID,
                  Active,
                  Certified,
                  PostalCode, [State], Qualified, [Type], Deactivated, DeactivationReason, DeactivationDate, Channel, PCAOccurance, PCADate
           FROM Contact
           WHERE RANK_ROW = 1; \
           """


def get_mkt_dim_contact_target_query():
    """Get Contact target data from mkt.DimContact"""
    return """
           SELECT ContactID,
                  UserID,
                  Active,
                  Certified,
                  PostalCode, [State], Qualified, [Type], Deactivated, DeactivationReason, DeactivationDate, Channel, PCAOccurance, PCADate, _watermark, _isdeleted, _auditstarteventkey
           FROM mkt.DimContact
           WHERE _isdeleted = 0 -- Only active records                          \
           """


def get_fact_order_source_query(comparison_date):
    """Get FactOrder source data from mktstage.SFData"""
    return f"""
    SELECT OrderID, OrderDate, LeadDate, LeadID, AssetID, ContactID, LeadCampaign
    FROM [mktstage].[SFData] S
    WHERE S.OrderDate = '{comparison_date}' AND S._isdeleted IS NULL AND S.OrderID IS NOT NULL;
    """


def get_fact_order_target_query(comparison_date_key):
    """Get FactOrder target data from mkt.FactOrder"""
    return f"""
    SELECT 
        O.OrderID, 
        OD.[Date] AS OrderDateKey, 
        LD.[Date] AS LeadDateKey, 
        L.LeadID, 
        A.AssetID, 
        CO.ContactID, 
        CA.CampaignID AS CampaignKey
    FROM [mkt].[FactOrder] F
    LEFT JOIN [mkt].[DimOrder] O ON F.OrderKey = O.OrderKey
    LEFT JOIN [mkt].[DimDate] OD ON F.OrderDateKey = OD.DateID
    LEFT JOIN [mkt].[DimDate] LD ON F.LeadDateKey = LD.DateID
    LEFT JOIN [mkt].[DimLead] L ON F.LeadKey = L.LeadKey
    LEFT JOIN [mkt].[DimAsset] A ON EXISTS (
        SELECT 1 FROM [mkt].[DimAssetGroup] AG 
        WHERE AG.AssetGroupKey = F.AssetGroupKey AND A.AssetGroup = AG.AssetGroup
    )
    LEFT JOIN [mkt].[DimContact] CO ON F.ContactKey = CO.ContactKey
    LEFT JOIN [mkt].[DimCampaign] CA ON F.CampaignKey = CA.CampaignKey
    WHERE F.OrderDateKey = {comparison_date_key} AND F._isdeleted = 0;
    """


def get_dim_order_source_query(comparison_date):
    """Get DimOrder source data from mktstage.SFData with transformations"""
    return f"""
    SELECT DISTINCT 
        OrderID = ISNULL(D.OrderID, 'Unknown'),
        OrderNumber = ISNULL(D.OrderNumber, 'Unknown'),
        OrderDate = D.OrderDate,
        OrderStatus = D.OrderStatus,
        Fulfillment = D.OrderFulfillment,
        Channel = ISNULL(D.OrderChannel, 'None'),
        SF_ProductName AS AssetType,
        CASE 
            WHEN D.SF_ProductName IN ('Thor B Ensemble', 'CC Blue Phone', 'Clarity Phone Thor A') THEN 'Home Phone' 
            WHEN D.SF_ProductName NOT IN ('Thor B Ensemble', 'CC Blue Phone', 'Clarity Phone Thor A') AND D.SF_ProductName IS NOT NULL THEN 'Mobile' 
            ELSE 'No Order' END AS AssetGroup,
        CASE 
            WHEN D.OrderStatus = 'Completed' THEN 1
            WHEN D.OrderStatus = 'In Process' THEN 2
            WHEN D.OrderStatus = 'Open' THEN 3
            WHEN D.OrderStatus = 'Shipped' THEN 4
            WHEN D.OrderStatus = 'Approved' THEN 5
            WHEN D.OrderStatus = 'Delivered' THEN 6
            WHEN D.OrderStatus = 'On Hold' THEN 7
            WHEN D.OrderStatus = 'Rejected' THEN 8
            WHEN D.OrderStatus = 'Draft' THEN 9
            WHEN D.OrderStatus = 'Cancelled' THEN 10
            ELSE 0 END AS StatusSort
    FROM mktstage.SFData AS D
    WHERE D.OrderDate = '{comparison_date}' AND D._isdeleted IS NULL AND D.OrderID IS NOT NULL;
    """


def get_dim_order_target_query(comparison_date_key):
    """Get DimOrder target data from mkt.DimOrder"""
    return f"""
    SELECT 
        OrderID,
        OrderNumber,
        OrderDate,
        OrderStatus,
        Fulfillment,
        Channel,
        AssetType,
        AssetGroup,
        StatusSort
    FROM mkt.DimOrder
    WHERE CAST(OrderDate AS DATE) = '{comparison_date_key // 10000}-{comparison_date_key // 100 % 100:02d}-{comparison_date_key % 100:02d}' 
    AND _isdeleted = 0;
    """


def get_fact_spend_target_query(comparison_date_key):
    """Get FactSpend target data from [mkt].[FactSpend] for a specific date key"""
    return f"""
    SELECT SpendDateKey, CampaignKey, TotalLeadCost, TotalOrderCost, TotalInstallCost, _watermark, _isdeleted, _auditstarteventkey
    FROM [mkt].[FactSpend]
    WHERE SpendDateKey = {comparison_date_key} AND _isdeleted = 0;
    """


def get_fact_spend_historical_source_query(comparison_date_key):
    """Get FactSpend historical source data from [Silver].[clm].[FactSpendHistory] for a specific date key"""
    return f"""
    SELECT 
        C.DateID as DateKey,
        B.CampaignKey,
        A.TotalLeadCost,
        A.TotalOrderCost,
        A.TotalInstallCost
    FROM Silver.clm.FactSpendHistory A
    JOIN mkt.DimDate C ON A.Date = C.Date
    JOIN mkt.DimCampaign B ON B.CampaignID = A.CampaignID
    WHERE C.DateID = {comparison_date_key};
    """


def get_fact_spend_current_source_query(comparison_date_key):
    """Get FactSpend current source data from [mktstage].[SpendCostPerLead] for a specific date key"""
    return f"""
    SELECT DateKey, CampaignKey, TotalLeadCost, TotalOrderCost, TotalInstallCost
    FROM mktstage.SpendCostPerLead
    WHERE DateKey = {comparison_date_key};
    """


def get_fact_forecast_target_query(comparison_date_key):
    """Get FactForecast target data from [mkt].[FactForecast] for a specific date key"""
    return f"""
    SELECT ForecastDateKey, CampaignKey, ForecastAmount, ForecastCostPerLead, ForecastLeads, ForecastCostPerOrder, ForecastOrders, _watermark, _isdeleted, _auditstarteventkey, ForecastLeadstoOrders
    FROM [mkt].[FactForecast]
    WHERE ForecastDateKey = {comparison_date_key} AND _isdeleted = 0;
    """


def get_fact_forecast_source_query(comparison_date_key):
    """Get FactForecast source data from Silver.[clm].[MDS_MarketingBudget] for a specific date key"""
    return f"""
    SELECT 
        D.DateID AS DateID,
        C.CampaignKey,
        A.BudgetAmount AS ForecastAmount,
        A.CostPerLead AS ForecastCostPerLead,
        A.ForecastedLeads AS ForecastLeads,
        A.CostPerOrder AS ForecastCostPerOrder,
        A.ForecastedOrders AS ForecastOrders
    FROM Silver.[clm].[MDS_MarketingBudget] A
    JOIN Gold.mkt.DimDate D ON D.Date = CAST(A.StartDate AS DATE)
    JOIN Gold.mkt.DimCampaign C ON C.MarketingChannel = A.Channel_Name AND C.MarketingSubChannel = A.SubChannel_Name
    WHERE DATEDIFF(DAY, A.StartDate, A.EndDate) > 26
        AND D.DateID = {comparison_date_key}
        AND C.CampaignName IS NOT NULL

    UNION ALL

    SELECT 
        D.DateID AS DateID,
        C.CampaignKey,
        A.BudgetAmount AS ForecastAmount,
        A.CostPerLead AS ForecastCostPerLead,
        A.ForecastedLeads AS ForecastLeads,
        A.CostPerOrder AS ForecastCostPerOrder,
        A.ForecastedOrders AS ForecastOrders
    FROM Silver.[clm].[MDS_MarketingBudget] A
    JOIN Gold.mkt.DimDate D ON D.Date = CAST(A.StartDate AS DATE)
    JOIN Gold.mkt.DimCampaign C ON C.SocialMedia = A.Channel_Name
    WHERE A.Channel_Name = 'DRTV'
        AND DATEDIFF(DAY, A.StartDate, A.EndDate) > 26
        AND D.DateID = {comparison_date_key};
    """


def get_select_data_days_ago(table_name, column_name, date):
    return f"SELECT * from {table_name} WHERE cast({column_name} as Date) = {date};"


def get_select_full_data(table_name):
    return f"SELECT * from {table_name};"


def get_id_data_source(table_name, date):
    return f"select Id,ContactId,AccountId from {table_name} where cast(CreatedDate as date) = '{date}'"


def get_id_data_target(table_name, date):
    return f"""select Id,ContactId,AccountId from (
select
*,
rank () over (partition by Id order by _watermark desc) as rnk
from {table_name})A
where A.rnk=1
and CAST(CONVERT(datetime, CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time') AS date)  = '{date}' 
"""


def get_contact_id_data_source(table_name, date):
    return f"select Id,AccountId,FirstName,LastName from {table_name} where cast(CreatedDate as date) = '{date}'"


def get_contact_id_data_target(table_name, date):
    return f"""select Id,AccountId,FirstName,LastName from (
select
*,
rank () over (partition by Id order by _watermark desc) as rnk
from {table_name})A
where A.rnk=1
and CAST(CONVERT(datetime, CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time') AS date)  = '{date}' 
"""


def get_asset_data_datewise_source(date):
    return f"""
select 
Id,
ContactId,
AccountId,
RootAssetId,
Product2Id,
ProductCode,
cast(CreatedDate as date) CreatedDate,
CreatedById,
Name,
Description,
OwnerId,
RecordTypeId,
CB_userID__c,
CC_Voice_Number__c,
Deleted__c,
Device_Deactivation_Reason__c,
Identifier__c,
Number__c,
Type__c
from  Salesforce.dbo.SF_Asset
where cast(CreatedDate as date) = '{date}'
order by Id;
"""


def get_asset_data_datewise_bronze(date):
    return f"""
 select 
Id,
ContactId,
AccountId,
RootAssetId,
Product2Id,
ProductCode,
 CAST(CONVERT(datetime, CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time') AS date) CreatedDate,
CreatedById,
Name,
Description,
OwnerId,
RecordTypeId,
CB_userID__c,
CC_Voice_Number__c,
Deleted__c,
Device_Deactivation_Reason__c,
Identifier__c,
Number__c,
Type__c
from(
select
*,
rank () over (partition by Id order by _watermark desc) as rnk
from Bronze.[salesforcebilling].[Asset])A
where A.rnk=1
and CAST(CONVERT(datetime, CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time') AS date)  = '{date}'
 
order by Id
 """


def get_contact_data_datewise_source(date):
    return f"""
    select
Id,
AccountId,
LastName,
FirstName,
RecordTypeId,
Phone,
MobilePhone,
HomePhone,
OtherPhone,
Email,
LeadSource,
OwnerId,
CreatedById,
LastModifiedById,
Active__c,
Address_Latitude__c,
Address_Longitude__c,
Business_Phone__c,
CC_Voice_Number__c,
Campaign__c,
Deactivated__c,
Qualified__c,
Region__c,
Type__c
from  Salesforce.dbo.SF_Contact
where cast(CreateDate as date) = '{date}';
"""


def get_contact_data_datewise_bronze(date):
    return f"""
select 
Id,
AccountId,
LastName,
FirstName,
RecordTypeId,
Phone,
MobilePhone,
HomePhone,
OtherPhone,
Email,
LeadSource,
OwnerId,
CreatedById,
LastModifiedById,
Active__c,
Address_Latitude__c,
Address_Longitude__c,
Business_Phone__c,
CC_Voice_Number__c,
Campaign__c,
Deactivated__c,
Qualified__c,
Region__c,
Type__c
from Bronze.[salesforcebilling].[Contact]
where CAST(CONVERT(datetime, CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time') AS date) = '{date}'
"""


def get_address_id_data_source(table_name, date):
    return f"select Id,[City__c],[Contact__c],[Zip_Postal_Code__c] from {table_name} where cast([LastModifiedDate] as date) = '{date}'"


def get_address_id_data_target(table_name, date):
    return f"""select Id,[City__c],[Contact__c],[Zip_Postal_Code__c] from (
select
*,
rank () over (partition by Id order by _watermark desc) as rnk
from {table_name})A
where A.rnk=1
and CAST(CONVERT(datetime, CONVERT(datetimeoffset, LastModifiedDate) AT TIME ZONE 'Pacific Standard Time') AS date)  = '{date}' 
"""


def get_recordtype_id_data_source(table_name, date):
    return f"select Id,[Name],[SobjectType] from {table_name} where cast([CreatedDate] as date) = '{date}'"


def get_recordtype_id_data_target(table_name, date):
    return f"""select Id,[Name],[SobjectType] from (
select
*,
rank () over (partition by Id order by _watermark desc) as rnk
from {table_name})A
where A.rnk=1
and CAST(CONVERT(datetime, CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time') AS date)  = '{date}' 
"""


def get_sf_case_history_source_query(comparison_date):
    return f"""
    SELECT CaseId, CreatedById, CreatedDate, DataType, Field, Id, IsDeleted, NewValue, OldValue
    FROM [SalesForce].[dbo].[SF_CaseHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    """


def get_sf_case_history_target_query(comparison_date):
    return f"""
    SELECT CaseId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, DataType, Field, Id, IsDeleted, NewValue, OldValue
    FROM [salesforce].[CaseHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    """


def get_sf_account_history_source_query(comparison_date):
    return f"""
    SELECT Id, AccountId, CreatedById, CreatedDate, Field, IsDeleted, NewValue, OldValue, DataType
    FROM [SalesForce].[dbo].[SF_AccountHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_account_history_target_query(comparison_date):
    return f"""
    SELECT Id, AccountId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, IsDeleted, NewValue, OldValue, DataType
    FROM [salesforce].[AccountHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_asset_history_source_query(comparison_date):
    return f"""
    SELECT Id, AssetId, CreatedById, CreatedDate, Field, IsDeleted, NewValue, OldValue, DataType
    FROM [SalesForce].[dbo].[SF_AssetHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_asset_history_target_query(comparison_date):
    return f"""
    SELECT Id, AssetId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, IsDeleted, NewValue, OldValue, DataType
    FROM [salesforce].[AssetHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_fieldwise_count_source(table_name, column_name):
    return f"""
 select  
CAST(CreatedDate AS date) CreatedDate,
	{column_name},
	count(*) as count
    from {table_name}
group by CAST(CreatedDate AS date) , {column_name}
having CAST(CreatedDate AS date) between '2023-10-10'and '2025-04-05'
order by CAST(CreatedDate AS date), {column_name}
"""


def get_fieldwise_count_target(table_name, column_name):
    return f"""
    select  
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE) CreatedDate,
	{column_name},
	count(*) as count
    from  {table_name}
group by 	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE), {column_name}
having CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE) between '2023-10-10'and '2025-04-05'
order by 
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE), {column_name}
"""


def get_sf_chatter_activity_source_query():
    return """
    SELECT Id, ParentId, PostCount, CommentCount, LikeReceivedCount, CommentReceivedCount
    FROM [SalesForce].[dbo].[SF_ChatterActivity]
    ORDER BY Id
    """

def get_sf_chatter_activity_target_query():
    return """
    SELECT Id, ParentId, PostCount, CommentCount, LikeReceivedCount, CommentReceivedCount
    FROM [salesforce].[ChatterActivity]
    ORDER BY Id
    """


def get_sf_contact_history_source_query(comparison_date):
    return f"""
    SELECT ContactId, CreatedById, CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, DataType
    FROM [SalesForce].[dbo].[SF_ContactHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_contact_history_target_query(comparison_date):
    return f"""
    SELECT ContactId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, DataType
    FROM [salesforce].[ContactHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_alorica_source_query():
    return """
           SELECT [UCID], [BCD_EMPID], [BCD_CALL_END], [TIME_OF_CALL], [BCD_CALL_DURATION1], [BCD_DISPOSITION], [BCD_TFN], [BCD_SOURCE_CODE], [BCD_ANI], [BCD_CALLER_FNAME], [BCD_CALLER_LNAME], [BCD_CALLER_ADDR1], [BCD_CALLER_ADDR2], [BCD_CALLER_CITY], [BCD_EMAIL], [English_Read___Speak], [Hearing_Loss], [Repeat_on_the_phone], [Internet_Service], [Internet_Provider], [Home_Landline], [Cell_Phone___Home_Phone], [Cell_Phone], [Appt_Time], [Else_Hearing_Loss], [Service_Type], [Outcome_Code], [FileName]
           FROM [Alorica].[dbo].[AloricaReconciliation]
           ORDER BY UCID \
           """


def get_alorica_target_query():
    return """
           SELECT [UCID], [BCD_EMPID], [BCD_CALL_END], [TIME_OF_CALL], [BCD_CALL_DURATION1], [BCD_DISPOSITION], [BCD_TFN], [BCD_SOURCE_CODE], [BCD_ANI], [BCD_CALLER_FNAME], [BCD_CALLER_LNAME], [BCD_CALLER_ADDR1], [BCD_CALLER_ADDR2], [BCD_CALLER_CITY], [BCD_EMAIL], [English_Read___Speak], [Hearing_Loss], [Repeat_on_the_phone], [Internet_Service], [Internet_Provider], [Home_Landline], [Cell_Phone___Home_Phone], [Cell_Phone], [Appt_Time], [Else_Hearing_Loss], [Service_Type], [Outcome_Code], [FileName]
           FROM [Alorica].[AloricaReconciliation]
           ORDER BY UCID \
           """


def get_sf_dialer_source_query(comparison_date):
    return f"""
    SELECT Id, OwnerId, IsDeleted, Name, CreatedDate, CreatedById, 
           LastModifiedById, Call_Attempts__c, Calling_Days__c, 
           Dialer_Status_Description__c, Disposition__c, Lead__c, Status__c, 
           Work_Order__c, Is_Work_Order_Contact_CreatedDate_Valid__c, Suppression_Formula__c, 
           Work_Order_Contact_DNC__c, Work_Order_Contact__c, Work_Order_Customer_Phone__c, 
           Work_Order_Customer_PostalCode__c, Work_Order_Labor_Source__c, Work_Order_ParentID__c, 
           Work_Order_Primary_Number__c, Work_Order_Secondary_Number__c, 
           Work_Order_Start_Time_Window__c, Work_Order_Status__c, Work_Order_Tertiary_Number__c, 
           Work_Order_Product__c
    FROM [SalesForce].[dbo].[SF_Dialer__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_dialer_target_query(comparison_date):
    return f"""
    SELECT Id, OwnerId, IsDeleted, Name, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, CreatedById, 
           LastModifiedById, Call_Attempts__c, Calling_Days__c, 
           Dialer_Status_Description__c, Disposition__c, Lead__c, Status__c, 
           Work_Order__c, Is_Work_Order_Contact_CreatedDate_Valid__c, Suppression_Formula__c, 
           Work_Order_Contact_DNC__c, Work_Order_Contact__c, Work_Order_Customer_Phone__c, 
           Work_Order_Customer_PostalCode__c, Work_Order_Labor_Source__c, Work_Order_ParentID__c, 
           Work_Order_Primary_Number__c, Work_Order_Secondary_Number__c, 
           Work_Order_Start_Time_Window__c, Work_Order_Status__c, Work_Order_Tertiary_Number__c, 
           Work_Order_Product__c
    FROM [salesforce].[Dialer__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_leadhistory_source_query(comparison_date):
    return f"""
    SELECT CreatedById, CreatedDate, DataType, Field, Id, IsDeleted, LeadId, NewValue, OldValue
    FROM [SalesForce].[dbo].[SF_LeadHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_leadhistory_target_query(comparison_date):
    return f"""
    SELECT CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, DataType, Field, Id, IsDeleted, LeadId, NewValue, OldValue
    FROM [salesforce].[LeadHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_note_source_query(comparison_date):
    return f"""
    SELECT Body, CreatedById, CreatedDate, Id, IsDeleted, IsPrivate, LastModifiedById, 
           OwnerId, ParentId, Title
    FROM [SalesForce].[dbo].[SF_Note]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_note_target_query(comparison_date):
    return f"""
    SELECT Body, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Id, IsDeleted, IsPrivate, LastModifiedById, 
           OwnerId, ParentId, Title
    FROM [salesforce].[Note]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_opportunitycontactrole_source_query(comparison_date):
    return f"""
    SELECT ContactId, CreatedById, CreatedDate, Id, IsDeleted, IsPrimary, LastModifiedById, 
           OpportunityId, Role
    FROM [SalesForce].[dbo].[SF_OpportunityContactRole]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_opportunitycontactrole_target_query(comparison_date):
    return f"""
    SELECT ContactId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Id, IsDeleted, IsPrimary, LastModifiedById, 
           OpportunityId, Role
    FROM [salesforce].[OpportunityContactRole]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_calltype_data_source_query():
    return f"""
SELECT [callType]
      ,[callback]
      ,[chanSpy]
      ,[confBridge]
      ,[description]
      ,[group]
      ,[isInbound]
      ,[isIncoming]
      ,[keepAlive]
      ,[numLines]
      ,[pbxPort]
      ,[pbxProxy]
      ,[sipfw]
      ,[sipua]
      ,[trace]
      ,[visible]
      ,[volumeModifier]
  FROM [CC_CDR].[CB].[CallType]
  order by [callType];
"""


def get_calltype_data_target_query():
    return f"""
SELECT DISTINCT [callType]
      ,[callback]
      ,[chanSpy]
      ,[confBridge]
      ,[description]
      ,[group]
      ,[isInbound]
      ,[isIncoming]
      ,[keepAlive]
      ,[numLines]
      ,[pbxPort]
      ,[pbxProxy]
      ,[sipfw]
      ,[sipua]
      ,[trace]
      ,[visible]
      ,[volumeModifier]
  FROM [Bronze].[couchbase].[callTypes]
  order by [callType];
"""


def get_lastmodifieddatewise_count(table_name, column_name):
    return f"""
    select count(*)  {column_name},
    cast(LastModifiedDate as date) LastModifiedDate
    from {table_name}
    group by cast(LastModifiedDate as date)
    order by cast(LastModifiedDate as date)
    """


def get_sf_orderhistory_source_query(comparison_date):
    return f"""
    SELECT CreatedById, CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, OrderId
    FROM [SalesForce].[dbo].[SF_OrderHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_orderhistory_target_query(comparison_date):
    return f"""
    SELECT CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, OrderId
    FROM [salesforce].[OrderHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_recordtype_source_query(comparison_date):
    return f"""
    SELECT BusinessProcessId, CreatedById, CreatedDate, Description, DeveloperName, Id, IsActive, 
           LastModifiedById, Name, NamespacePrefix, SobjectType
    FROM [SalesForce].[dbo].[SF_RecordType]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_recordtype_target_query(comparison_date):
    return f"""
    SELECT BusinessProcessId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Description, DeveloperName, Id, IsActive, 
           LastModifiedById, Name, NamespacePrefix, SobjectType
    FROM [salesforce].[RecordType]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_orderitemhistory_source_query(comparison_date):
    return f"""
    SELECT CreatedById, CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, OrderItemId
    FROM [SalesForce].[dbo].[SF_OrderItemHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_orderitemhistory_target_query(comparison_date):
    return f"""
    SELECT CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, OrderItemId
    FROM [salesforce].[OrderItemHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_survey_response__c_source_query(comparison_date):
    return f"""
    SELECT Campaign__c, Case__c, Contact__c, CreatedById, CreatedDate, Id, IsDeleted,
           LastModifiedById, Name, OwnerId,
           Question_10__c, Question_1__c, Question_2__c, Question_3__c, Question_4__c, Question_5__c,
           Question_6__c, Question_7__c, Question_8__c, Question_9__c, RecordTypeId, Response_10__c,
           Response_1__c, Response_2__c, Response_3__c, Response_4__c, Response_5__c, Response_6__c,
           Response_7__c, Response_8__c, Response_9__c, Survey_Number__c, Survey_Response_Name__c,
           Work_Order__c, Consent_Form_Answer__c, Consent_Form_Question__c,
           Survey_Start_Time__c, Labor_Source__c, Technician__c
    FROM [SalesForce].[dbo].[SF_Survey_Response__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_survey_response__c_target_query(comparison_date):
    return f"""
    SELECT Campaign__c, Case__c, Contact__c, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Id, IsDeleted, LastModifiedById, Name, OwnerId,
           Question_10__c, Question_1__c, Question_2__c, Question_3__c, Question_4__c, Question_5__c,
           Question_6__c, Question_7__c, Question_8__c, Question_9__c, RecordTypeId, Response_10__c,
           Response_1__c, Response_2__c, Response_3__c, Response_4__c, Response_5__c, Response_6__c,
           Response_7__c, Response_8__c, Response_9__c, Survey_Number__c, Survey_Response_Name__c,
           Work_Order__c, Consent_Form_Answer__c, Consent_Form_Question__c,
           Survey_Start_Time__c, Labor_Source__c, Technician__c
    FROM [salesforce].[Survey_Response__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_transunion_response__c_source_query(comparison_date):
    return f"""
    SELECT Contact__c, CreatedById, CreatedDate, Description__c, Id, IsDeleted,
           LastModifiedById, Name, Order__c, OwnerId, Result__c, Risk_Code__c,
           Work_Order__c, Current_Address_Verification_from_File__c,
           Current_Address_Verification_Vendor_File__c, DOB_Verification_from_File__c,
           DOB_Verification_from_Vendor_File__c, First_Name_Verification_from_File__c,
           First_Name_Verification_from_Vendor_File__c, Last_Name_Verification_from_File__c,
           Last_Name_Verification_Vendor_File__c, Phone_Number_Verification_from_File__c,
           Phone_Number_Verification_Vendor_File__c, Previous_Address_Verification_from_File__c,
           Previous_Address_Verification_from_VF__c, SSN_Verification_from_File__c,
           SSN_Verification_Status_Vendor_File__c
    FROM [SalesForce].[dbo].[SF_TransUnion_Response__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_transunion_response__c_target_query(comparison_date):
    return f"""
    SELECT Contact__c, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Description__c, Id, IsDeleted,
           LastModifiedById, Name, Order__c, OwnerId, Result__c, Risk_Code__c,
           Work_Order__c, Current_Address_Verification_from_File__c,
           Current_Address_Verification_Vendor_File__c, DOB_Verification_from_File__c,
           DOB_Verification_from_Vendor_File__c, First_Name_Verification_from_File__c,
           First_Name_Verification_from_Vendor_File__c, Last_Name_Verification_from_File__c,
           Last_Name_Verification_Vendor_File__c, Phone_Number_Verification_from_File__c,
           Phone_Number_Verification_Vendor_File__c, Previous_Address_Verification_from_File__c,
           Previous_Address_Verification_from_VF__c, SSN_Verification_from_File__c,
           SSN_Verification_Status_Vendor_File__c
    FROM [salesforce].[TransUnion_Response__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_workorderhistory_source_query(comparison_date):
    return f"""
    SELECT CreatedById, CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, WorkOrderId
    FROM [SalesForce].[dbo].[SF_WorkOrderHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_workorderhistory_target_query(comparison_date):
    return f"""
    SELECT CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, Id, IsDeleted, NewValue, OldValue, WorkOrderId
    FROM [salesforce].[WorkOrderHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_workorderlineitem_source_query(comparison_date):
    return f"""
    SELECT AssetId, City, Country, CreatedById, CreatedDate, Description, Discount, Duration,
           DurationInMinutes, DurationType, EndDate, GeocodeAccuracy, Id, IsClosed, IsDeleted,
           LastModifiedById, Latitude, LineItemNumber, ListPrice, Longitude, OrderId, ParentWorkOrderLineItemId,
           PostalCode, PricebookEntryId, Priority, Product2Id, Quantity, RootWorkOrderLineItemId,
           ServiceAppointmentCount, StartDate, State, Status, StatusCategory, Street, Subject,
           Subtotal, TotalPrice, UnitPrice, WorkOrderId, LocationId
    FROM [SalesForce].[dbo].[SF_WorkOrderLineItem]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_workorderlineitem_target_query(comparison_date):
    return f"""
    SELECT AssetId, City, Country, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Description, Discount, Duration,
           DurationInMinutes, DurationType, EndDate, GeocodeAccuracy, Id, IsClosed, IsDeleted,
           LastModifiedById, Latitude, LineItemNumber, ListPrice, Longitude, OrderId, ParentWorkOrderLineItemId,
           PostalCode, PricebookEntryId, Priority, Product2Id, Quantity, RootWorkOrderLineItemId,
           ServiceAppointmentCount, StartDate, State, Status, StatusCategory, Street, Subject,
           Subtotal, TotalPrice, UnitPrice, WorkOrderId, LocationId
    FROM [salesforce].[WorkOrderLineItem]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_addresses__c_source_query(comparison_date):
    return f"""
    SELECT Account__c, Active__c, Asset__c, City__c, Contact__c, Country__c, CreatedById, CreatedDate,
           e911__c, Fields_To_Update__c, Id, IsDeleted, IsValidated__c, LastModifiedById,
           Legacy_ID__c, Name, OwnerId, Primary__c, State_Province__c, Street__c,
           Update_Account_Billing_Address__c, Update_Account_Shipping_Addres__c, Zip_Postal_Code__c,
           Apt_Unit_Suite__c
    FROM [SalesForce].[dbo].[SF_Addresses__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_addresses__c_target_query(comparison_date):
    return f"""
    SELECT Account__c, Active__c, Asset__c, City__c, Contact__c, Country__c, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate,
           e911__c, Fields_To_Update__c, Id, IsDeleted, IsValidated__c, LastModifiedById,
           Legacy_ID__c, Name, OwnerId, Primary__c, State_Province__c, Street__c,
           Update_Account_Billing_Address__c, Update_Account_Shipping_Addres__c, Zip_Postal_Code__c,
           Apt_Unit_Suite__c
    FROM [salesforce].[Addresses__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_audit_log__c_source_query(comparison_date):
    return f"""
    SELECT Asset__c, Contact__c, CreatedById, CreatedDate, Encrypted_New_Value__c,
           Encrypted_Original_Value__c, Field__c, Id, IsDeleted, LastModifiedById,
           Name, New_Value__c, Original_Value__c, OwnerId, User__c
    FROM [SalesForce].[dbo].[SF_Audit_Log__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_audit_log__c_target_query(comparison_date):
    return f"""
    SELECT Asset__c, Contact__c, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Encrypted_New_Value__c,
           Encrypted_Original_Value__c, Field__c, Id, IsDeleted, LastModifiedById,
           Name, New_Value__c, Original_Value__c, OwnerId, User__c
    FROM [salesforce].[Audit_Log__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_ccws_asset_history__c_source_query(comparison_date):
    return f"""
    SELECT active__c, Asset__c, CreatedById, CreatedDate, deviceID__c, generated__c, Id,
           IsDeleted, LastModifiedById, lastUpdated_deviceID_userID__c, Name, OwnerId, type__c, userID__c
    FROM [SalesForce].[dbo].[SF_CCWS_Asset_History__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_ccws_asset_history__c_target_query(comparison_date):
    return f"""
    SELECT active__c, Asset__c, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, deviceID__c, generated__c, Id,
           IsDeleted, LastModifiedById, lastUpdated_deviceID_userID__c, Name, OwnerId, type__c, userID__c
    FROM [salesforce].[CCWS_Asset_History__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_ccws_asset__c_source_query(comparison_date):
    return f"""
    SELECT active__c, code__c, configVersion__c, countryCode__c, CreatedById, CreatedDate,
           deviceID__c, deviceState__c, deviceType__c, firmwareVersion__c, generated__c, Id, IsDeleted,
           LastModifiedById, Name, number__c, OwnerId, partnerCode__c, POMStatus__c, PSTNState__c,
           pushToken__c, SIPLocalState__c, SIPRemoteState__c, type__c, Original_DeviceType__c,
           Service_Limitation_IP_Address__c
    FROM [SalesForce].[dbo].[SF_CCWS_Asset__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_ccws_asset__c_target_query(comparison_date):
    return f"""
    SELECT active__c, code__c, configVersion__c, countryCode__c, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate,
           deviceID__c, deviceState__c, deviceType__c, firmwareVersion__c, generated__c, Id, IsDeleted,
           LastModifiedById, Name, number__c, OwnerId, partnerCode__c, POMStatus__c, PSTNState__c,
           pushToken__c, SIPLocalState__c, SIPRemoteState__c, type__c, Original_DeviceType__c,
           Service_Limitation_IP_Address__c
    FROM [salesforce].[CCWS_Asset__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_campaignhistory_source_query(comparison_date):
    return f"""
    SELECT CampaignId, CreatedById, CreatedDate, Field, Id, IsDeleted, NewValue, OldValue
    FROM [SalesForce].[dbo].[SF_CampaignHistory]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_campaignhistory_target_query(comparison_date):
    return f"""
    SELECT CampaignId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Field, Id, IsDeleted, NewValue, OldValue
    FROM [salesforce].[CampaignHistory]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_campaignmember_source_query(comparison_date):
    return f"""
    SELECT CampaignId, City, CompanyOrAccount, ContactId, Country, CreatedById, CreatedDate,
           Description, DoNotCall, Email, Fax, FirstName, HasOptedOutOfEmail,
           HasOptedOutOfFax, HasResponded, Id, IsDeleted, LastModifiedById,
           LastName, LeadId, LeadOrContactId, LeadOrContactOwnerId, LeadSource,
           Legacy_Campaign_Member_ID__c, MobilePhone, Name, Phone, PostalCode, Salutation,
           State, Status, Street, Title, Type
    FROM [SalesForce].[dbo].[SF_CampaignMember]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_campaignmember_target_query(comparison_date):
    return f"""
    SELECT CampaignId, City, CompanyOrAccount, ContactId, Country, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate,
           Description, DoNotCall, Email, Fax, FirstName, HasOptedOutOfEmail,
           HasOptedOutOfFax, HasResponded, Id, IsDeleted, LastModifiedById,
           LastName, LeadId, LeadOrContactId, LeadOrContactOwnerId, LeadSource,
           Legacy_Campaign_Member_ID__c, MobilePhone, Name, Phone, PostalCode, Salutation,
           State, Status, Street, Title, Type
    FROM [salesforce].[CampaignMember]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_event_source_query(comparison_date):
    return f"""
    SELECT AccountId, CreatedById, CreatedDate, Description, DurationInMinutes, EventSubtype,
           GroupEventType, Id, IsAllDayEvent, IsArchived, IsChild, IsDeleted, IsGroupEvent,
           IsPrivate, IsRecurrence, IsRecurrence2, IsRecurrence2Exception, IsRecurrence2Exclusion,
           IsReminderSet, LastModifiedById, Legacy_Account_Id__c, Legacy_Event_ID__c,
           Legacy_Task_ID__c, Legacy_Task_Id_Recurring__c, Legacy_WhatId__c, Legacy_WhoId__c,
           Location, OwnerId, rcsfl__Call_Recording__c, rcsfl__CALL_UNIQUE_ID__c, rcsfl__CALL_UUID__c,
           rcsfl__key__c, rcsfl__RC_Logging_Type__c, rcsfl__Recording_Information__c, ShowAs,
           Subject, Type, WhatCount, WhatId, WhoCount, WhoId, isPCFApprovalFax__c,
           Call_Disposition__c, Call_Confirmation_Details__c, Number_Dialed__c, Skill_Name__c,
           UndecidedEventInviteeIds, AcceptedEventInviteeIds, DeclinedEventInviteeIds, EventWhoIds
    FROM [SalesForce].[dbo].[SF_Event]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_event_target_query(comparison_date):
    return f"""
    SELECT AccountId, CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, Description, DurationInMinutes, EventSubtype,
           GroupEventType, Id, IsAllDayEvent, IsArchived, IsChild, IsDeleted, IsGroupEvent,
           IsPrivate, IsRecurrence, IsRecurrence2, IsRecurrence2Exception, IsRecurrence2Exclusion,
           IsReminderSet, LastModifiedById, Legacy_Account_Id__c, Legacy_Event_ID__c,
           Legacy_Task_ID__c, Legacy_Task_Id_Recurring__c, Legacy_WhatId__c, Legacy_WhoId__c,
           Location, OwnerId, rcsfl__Call_Recording__c, rcsfl__CALL_UNIQUE_ID__c, rcsfl__CALL_UUID__c,
           rcsfl__key__c, rcsfl__RC_Logging_Type__c, rcsfl__Recording_Information__c, ShowAs,
           Subject, Type, WhatCount, WhatId, WhoCount, WhoId, isPCFApprovalFax__c,
           Call_Disposition__c, Call_Confirmation_Details__c, Number_Dialed__c, Skill_Name__c,
           UndecidedEventInviteeIds, AcceptedEventInviteeIds, DeclinedEventInviteeIds, EventWhoIds
    FROM [salesforce].[Event]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_user_source_query(comparison_date):
    return f"""
    SELECT AboutMe, AccountId, Alias, BadgeText, BannerPhotoUrl, CallCenterId, City,
           CommunityNickname, CompanyName, ContactId, Country, CreatedById,
           CreatedDate, DefaultGroupNotificationFrequency, DelegatedApproverId,
           Department, DigestFrequency, Division, Email, EmailEncodingKey, EmailPreferencesAutoBcc,
           EmailPreferencesAutoBccStayInTouch, EmailPreferencesStayInTouchReminder, EmployeeNumber,
           ERP_ID__c, Extension, Fax, FederationIdentifier, FirstName, ForecastEnabled,
           FullPhotoUrl, GeocodeAccuracy, Id, IndividualId, IsActive, IsExtIndicatorVisible,
           IsProfilePhotoActive, LanguageLocaleKey, LastModifiedById, LastName, Latitude,
           Legacy_ID__c, legacyCreatedbyID__c, LocaleSidKey, Location_ID__c, Longitude, ManagerId,
           MediumBannerPhotoUrl, MediumPhotoUrl, MiddleName, MobilePhone, Name,
           OutOfOfficeMessage, Phone, PostalCode, ReceivesAdminInfoEmails, ReceivesInfoEmails,
           Region__c, SenderEmail, SenderName, Signature, SmallBannerPhotoUrl, SmallPhotoUrl,
           State, StayInTouchNote, StayInTouchSignature, StayInTouchSubject, Street, Suffix,
           Title, Username, UserPermissionsAvantgoUser, UserPermissionsCallCenterAutoLogin,
           UserPermissionsInteractionUser, UserPermissionsKnowledgeUser, UserPermissionsMarketingUser,
           UserPermissionsMobileUser, UserPermissionsOfflineUser, UserPermissionsSFContentUser,
           UserPermissionsSupportUser, UserPreferencesActivityRemindersPopup,
           UserPreferencesApexPagesDeveloperMode, UserPreferencesCacheDiagnostics,
           UserPreferencesCreateLEXAppsWTShown, UserPreferencesDisableAllFeedsEmail,
           UserPreferencesDisableBookmarkEmail, UserPreferencesDisableChangeCommentEmail,
           UserPreferencesDisableEndorsementEmail, UserPreferencesDisableFileShareNotificationsForApi,
           UserPreferencesDisableFollowersEmail, UserPreferencesDisableLaterCommentEmail,
           UserPreferencesDisableLikeEmail, UserPreferencesDisableMentionsPostEmail,
           UserPreferencesDisableMessageEmail, UserPreferencesDisableProfilePostEmail,
           UserPreferencesDisableSharePostEmail, UserPreferencesDisCommentAfterLikeEmail,
           UserPreferencesDisMentionsCommentEmail, UserPreferencesDisProfPostCommentEmail,
           UserPreferencesEnableAutoSubForFeeds, UserPreferencesEventRemindersCheckboxDefault,
           UserPreferencesExcludeMailAppAttachments, UserPreferencesFavoritesShowTopFavorites,
           UserPreferencesFavoritesWTShown, UserPreferencesGlobalNavBarWTShown,
           UserPreferencesGlobalNavGridMenuWTShown, UserPreferencesHasCelebrationBadge,
           UserPreferencesHideBiggerPhotoCallout, UserPreferencesHideChatterOnboardingSplash,
           UserPreferencesHideCSNDesktopTask, UserPreferencesHideCSNGetChatterMobileTask,
           UserPreferencesHideEndUserOnboardingAssistantModal, UserPreferencesHideLightningMigrationModal,
           UserPreferencesHideS1BrowserUI, UserPreferencesHideSecondChatterOnboardingSplash,
           UserPreferencesHideSfxWelcomeMat, UserPreferencesLightningExperiencePreferred,
           UserPreferencesNewLightningReportRunPageEnabled, UserPreferencesPathAssistantCollapsed,
           UserPreferencesPipelineViewHideHelpPopover, UserPreferencesPreviewCustomTheme,
           UserPreferencesRecordHomeReservedWTShown, UserPreferencesRecordHomeSectionCollapseWTShown,
           UserPreferencesReminderSoundOff, UserPreferencesShowCityToExternalUsers,
           UserPreferencesShowCityToGuestUsers, UserPreferencesShowCountryToExternalUsers,
           UserPreferencesShowCountryToGuestUsers, UserPreferencesShowEmailToExternalUsers,
           UserPreferencesShowEmailToGuestUsers, UserPreferencesShowFaxToExternalUsers,
           UserPreferencesShowFaxToGuestUsers, UserPreferencesShowManagerToExternalUsers,
           UserPreferencesShowManagerToGuestUsers, UserPreferencesShowMobilePhoneToExternalUsers,
           UserPreferencesShowMobilePhoneToGuestUsers, UserPreferencesShowPostalCodeToExternalUsers,
           UserPreferencesShowPostalCodeToGuestUsers, UserPreferencesShowProfilePicToGuestUsers,
           UserPreferencesShowStateToExternalUsers, UserPreferencesShowStateToGuestUsers,
           UserPreferencesShowStreetAddressToExternalUsers, UserPreferencesShowStreetAddressToGuestUsers,
           UserPreferencesShowTitleToExternalUsers, UserPreferencesShowTitleToGuestUsers,
           UserPreferencesShowWorkPhoneToExternalUsers, UserPreferencesShowWorkPhoneToGuestUsers,
           UserPreferencesSortFeedByComment, UserPreferencesSuppressEventSFXReminders,
           UserPreferencesSuppressTaskSFXReminders, UserPreferencesTaskRemindersCheckboxDefault,
           UserPreferencesUserDebugModePref, UserRoleId, UserType, Description__c, Manager__c,
           maps__AllowMapsExports__c, maps__BetaTester__c, maps__DefaultLatitude__c,
           maps__DefaultLongitude__c, maps__DefaultProximityRadius__c, maps__DefaultType__c,
           maps__DefaultZoomLevel__c, maps__DeviceId__c, maps__DeviceVendor__c,
           maps__EditMapsOrgWideQueries__c, maps__FinishedAdvRouteSetup__c, maps__MapsSetting__c,
           maps__MaxExportSize__c, maps__MaxQuerySize__c, maps__PreferredTypeOfMeasurement__c,
           maps__ReceiveBatchExceptionEmails__c, maps__TestUserLookup__c, maps__TPApprover__c,
           maps__TPPublisher__c, maps__Version__c, pi__Can_View_Not_Assigned_Prospects__c,
           pi__Pardot_Api_Key__c, pi__Pardot_Api_Version__c, pi__Pardot_User_Id__c,
           pi__Pardot_User_Key__c, pi__Pardot_User_Role__c, Site__c,
           UserPreferencesHideBrowseProductRedirectConfirmation,
           UserPreferencesHideOnlineSalesAppWelcomeMat, UserPreferencesReverseOpenActivitiesView,
           UserPreferencesSRHOverrideActivities, UserPreferencesHideStatementsRedirectConfirmation,
           UserPreferencesNativeEmailClient, UserPreferencesSendListEmailThroughExternalService,
           Locale_Code__c, UserPreferencesHasSentWarningEmail, UserPreferencesHasSentWarningEmail238,
           UserPreferencesHasSentWarningEmail240, UserPreferencesReceiveNoNotificationsAsApprover,
           UserPreferencesReceiveNotificationsAsDelegatedApprover, UserPreferencesShowForecastingChangeSignals
    FROM [SalesForce].[dbo].[SF_User]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_user_target_query(comparison_date):
    return f"""
    SELECT AboutMe, AccountId, Alias, BadgeText, BannerPhotoUrl, CallCenterId, City,
           CommunityNickname, CompanyName, ContactId, Country, CreatedById,
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate,
           DefaultGroupNotificationFrequency, DelegatedApproverId,
           Department, DigestFrequency, Division, Email, EmailEncodingKey, EmailPreferencesAutoBcc,
           EmailPreferencesAutoBccStayInTouch, EmailPreferencesStayInTouchReminder, EmployeeNumber,
           ERP_ID__c, Extension, Fax, FederationIdentifier, FirstName, ForecastEnabled,
           FullPhotoUrl, GeocodeAccuracy, Id, IndividualId, IsActive, IsExtIndicatorVisible,
           IsProfilePhotoActive, LanguageLocaleKey, LastModifiedById, LastName, Latitude,
           Legacy_ID__c, legacyCreatedbyID__c, LocaleSidKey, Location_ID__c, Longitude, ManagerId,
           MediumBannerPhotoUrl, MediumPhotoUrl, MiddleName, MobilePhone, Name,
           OutOfOfficeMessage, Phone, PostalCode, ReceivesAdminInfoEmails, ReceivesInfoEmails,
           Region__c, SenderEmail, SenderName, Signature, SmallBannerPhotoUrl, SmallPhotoUrl,
           State, StayInTouchNote, StayInTouchSignature, StayInTouchSubject, Street, Suffix,
           Title, Username, UserPermissionsAvantgoUser, UserPermissionsCallCenterAutoLogin,
           UserPermissionsInteractionUser, UserPermissionsKnowledgeUser, UserPermissionsMarketingUser,
           UserPermissionsMobileUser, UserPermissionsOfflineUser, UserPermissionsSFContentUser,
           UserPermissionsSupportUser, UserPreferencesActivityRemindersPopup,
           UserPreferencesApexPagesDeveloperMode, UserPreferencesCacheDiagnostics,
           UserPreferencesCreateLEXAppsWTShown, UserPreferencesDisableAllFeedsEmail,
           UserPreferencesDisableBookmarkEmail, UserPreferencesDisableChangeCommentEmail,
           UserPreferencesDisableEndorsementEmail, UserPreferencesDisableFileShareNotificationsForApi,
           UserPreferencesDisableFollowersEmail, UserPreferencesDisableLaterCommentEmail,
           UserPreferencesDisableLikeEmail, UserPreferencesDisableMentionsPostEmail,
           UserPreferencesDisableMessageEmail, UserPreferencesDisableProfilePostEmail,
           UserPreferencesDisableSharePostEmail, UserPreferencesDisCommentAfterLikeEmail,
           UserPreferencesDisMentionsCommentEmail, UserPreferencesDisProfPostCommentEmail,
           UserPreferencesEnableAutoSubForFeeds, UserPreferencesEventRemindersCheckboxDefault,
           UserPreferencesExcludeMailAppAttachments, UserPreferencesFavoritesShowTopFavorites,
           UserPreferencesFavoritesWTShown, UserPreferencesGlobalNavBarWTShown,
           UserPreferencesGlobalNavGridMenuWTShown, UserPreferencesHasCelebrationBadge,
           UserPreferencesHideBiggerPhotoCallout, UserPreferencesHideChatterOnboardingSplash,
           UserPreferencesHideCSNDesktopTask, UserPreferencesHideCSNGetChatterMobileTask,
           UserPreferencesHideEndUserOnboardingAssistantModal, UserPreferencesHideLightningMigrationModal,
           UserPreferencesHideS1BrowserUI, UserPreferencesHideSecondChatterOnboardingSplash,
           UserPreferencesHideSfxWelcomeMat, UserPreferencesLightningExperiencePreferred,
           UserPreferencesNewLightningReportRunPageEnabled, UserPreferencesPathAssistantCollapsed,
           UserPreferencesPipelineViewHideHelpPopover, UserPreferencesPreviewCustomTheme,
           UserPreferencesRecordHomeReservedWTShown, UserPreferencesRecordHomeSectionCollapseWTShown,
           UserPreferencesReminderSoundOff, UserPreferencesShowCityToExternalUsers,
           UserPreferencesShowCityToGuestUsers, UserPreferencesShowCountryToExternalUsers,
           UserPreferencesShowCountryToGuestUsers, UserPreferencesShowEmailToExternalUsers,
           UserPreferencesShowEmailToGuestUsers, UserPreferencesShowFaxToExternalUsers,
           UserPreferencesShowFaxToGuestUsers, UserPreferencesShowManagerToExternalUsers,
           UserPreferencesShowManagerToGuestUsers, UserPreferencesShowMobilePhoneToExternalUsers,
           UserPreferencesShowMobilePhoneToGuestUsers, UserPreferencesShowPostalCodeToExternalUsers,
           UserPreferencesShowPostalCodeToGuestUsers, UserPreferencesShowProfilePicToGuestUsers,
           UserPreferencesShowStateToExternalUsers, UserPreferencesShowStateToGuestUsers,
           UserPreferencesShowStreetAddressToExternalUsers, UserPreferencesShowStreetAddressToGuestUsers,
           UserPreferencesShowTitleToExternalUsers, UserPreferencesShowTitleToGuestUsers,
           UserPreferencesShowWorkPhoneToExternalUsers, UserPreferencesShowWorkPhoneToGuestUsers,
           UserPreferencesSortFeedByComment, UserPreferencesSuppressEventSFXReminders,
           UserPreferencesSuppressTaskSFXReminders, UserPreferencesTaskRemindersCheckboxDefault,
           UserPreferencesUserDebugModePref, UserRoleId, UserType, Description__c, Manager__c,
           maps__AllowMapsExports__c, maps__BetaTester__c, maps__DefaultLatitude__c,
           maps__DefaultLongitude__c, maps__DefaultProximityRadius__c, maps__DefaultType__c,
           maps__DefaultZoomLevel__c, maps__DeviceId__c, maps__DeviceVendor__c,
           maps__EditMapsOrgWideQueries__c, maps__FinishedAdvRouteSetup__c, maps__MapsSetting__c,
           maps__MaxExportSize__c, maps__MaxQuerySize__c, maps__PreferredTypeOfMeasurement__c,
           maps__ReceiveBatchExceptionEmails__c, maps__TestUserLookup__c, maps__TPApprover__c,
           maps__TPPublisher__c, maps__Version__c, pi__Can_View_Not_Assigned_Prospects__c,
           pi__Pardot_Api_Key__c, pi__Pardot_Api_Version__c, pi__Pardot_User_Id__c,
           pi__Pardot_User_Key__c, pi__Pardot_User_Role__c, Site__c,
           UserPreferencesHideBrowseProductRedirectConfirmation,
           UserPreferencesHideOnlineSalesAppWelcomeMat, UserPreferencesReverseOpenActivitiesView,
           UserPreferencesSRHOverrideActivities, UserPreferencesHideStatementsRedirectConfirmation,
           UserPreferencesNativeEmailClient, UserPreferencesSendListEmailThroughExternalService,
           Locale_Code__c, UserPreferencesHasSentWarningEmail, UserPreferencesHasSentWarningEmail238,
           UserPreferencesHasSentWarningEmail240, UserPreferencesReceiveNoNotificationsAsApprover,
           UserPreferencesReceiveNotificationsAsDelegatedApprover, UserPreferencesShowForecastingChangeSignals
    FROM [salesforce].[User]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_account_source_query(comparison_date):
    return f"""
    SELECT AccountAuto__c, AccountNumber, AccountSource, AnnualRevenue, BillingCity, BillingCountry,
           BillingGeocodeAccuracy, BillingLatitude, BillingLongitude, BillingPostalCode, BillingState,
           BillingStreet, Business_Phone__c, Campaign__c, CCBridge_Version__c, Channel__c,
           ClearCaptions_Account_Number__c, Combined_usage_for_household__c, CompanyToken__c,
           Created_From_Portal__c, CreatedById, CreatedDate, Days_Since_Activity__c, Default_Text__c,
           Description, Estimated_Licenses__c, Fax, FCC_Access_Licenses__c, Google_Maps_Link__c,
           GP_Customer_ID__c, Hearing_Professional_Stage__c, Id, Industry, Is_Lead_Converted__c,
           IsDeleted, Jigsaw, JigsawCompanyId, LastModifiedById,
           Legacy_Created_By__c, Legacy_ID__c, Legacy_Owner_ID__c,
           Marketing_Material__c, Marketing_Materials__c, MasterRecordId, Name, NumberOfEmployees,
           OwnerId, Ownership, ParentId, PCF_Processing__c, Phone, PhotoUrl,
           Rating, RecordTypeId, Region__c, Satisfaction_Indicator__c, Satisfaction_Level__c,
           ShippingCity, ShippingCountry, ShippingGeocodeAccuracy, ShippingLatitude, ShippingLongitude,
           ShippingPostalCode, ShippingState, ShippingStreet, Sic, SicDesc, Silanis_Fast_Track_Id__c,
           Site, Status__c, TickerSymbol, Total_Won_Opportunities__c, Type, utm_campaign__c,
           utm_content__c, utm_medium__c, utm_source__c, utm_term__c, Website, Account_Request_Status__c,
           Competition__c, Demo_Kit__c, HCP_Stage__c, HCP_Sub_Stage__c, maps__AssignmentRule__c,
           Office_Management_Syatem__c, Stage__c, Requested_By__c
    FROM [SalesForce].[dbo].[SF_Account]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_account_target_query(comparison_date):
    return f"""
    SELECT AccountAuto__c, AccountNumber, AccountSource, AnnualRevenue, BillingCity, BillingCountry,
           BillingGeocodeAccuracy, BillingLatitude, BillingLongitude, BillingPostalCode, BillingState,
           BillingStreet, Business_Phone__c, Campaign__c, CCBridge_Version__c, Channel__c,
           ClearCaptions_Account_Number__c, Combined_usage_for_household__c, CompanyToken__c,
           Created_From_Portal__c, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Days_Since_Activity__c, Default_Text__c,
           Description, Estimated_Licenses__c, Fax, FCC_Access_Licenses__c, Google_Maps_Link__c,
           GP_Customer_ID__c, Hearing_Professional_Stage__c, Id, Industry, Is_Lead_Converted__c,
           IsDeleted, Jigsaw, JigsawCompanyId, LastModifiedById,
           Legacy_Created_By__c, Legacy_ID__c, Legacy_Owner_ID__c,
           Marketing_Material__c, Marketing_Materials__c, MasterRecordId, Name, NumberOfEmployees,
           OwnerId, Ownership, ParentId, PCF_Processing__c, Phone, PhotoUrl,
           Rating, RecordTypeId, Region__c, Satisfaction_Indicator__c, Satisfaction_Level__c,
           ShippingCity, ShippingCountry, ShippingGeocodeAccuracy, ShippingLatitude, ShippingLongitude,
           ShippingPostalCode, ShippingState, ShippingStreet, Sic, SicDesc, Silanis_Fast_Track_Id__c,
           Site, Status__c, TickerSymbol, Total_Won_Opportunities__c, Type, utm_campaign__c,
           utm_content__c, utm_medium__c, utm_source__c, utm_term__c, Website, Account_Request_Status__c,
           Competition__c, Demo_Kit__c, HCP_Stage__c, HCP_Sub_Stage__c, maps__AssignmentRule__c,
           Office_Management_Syatem__c, Stage__c, Requested_By__c
    FROM [salesforce].[Account]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_customer_document_source_query(comparison_date):
    return f"""
    SELECT Account__c, Case__c, Contact__c, CreatedById, CreatedDate, Document_Name__c,
           Document_Type__c, Id, IsDeleted, LastModifiedById, Legacy_Id__c, Name,
           Original_File_Name__c, OwnerId, RecordTypeId, Created_from_lead_conversion__c,
           Document_URL__c, Is_Address_Validated__c, Is_DOB_Validated__c, Is_Name_Validated__c,
           Is_Phone_Validated__c, Is_SSN_Validated__c, Send_Email__c, Status__c, Acceptable_Documents__c,
           Document_Purpose__c, Phone_Check__c, Has_Consented__c,
           Active__c, Consent_Source__c, POA_Address__c,
           POA_Email__c, POA_First_Name__c, POA_Last_Name__c, POA_Phone__c, Prior_Remediation_Consent_List__c,
           Remediation_Consent_Template__c
    FROM [SalesForce].[dbo].[SF_Customer_Document__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_customer_document_target_query(comparison_date):
    return f"""
    SELECT Account__c, Case__c, Contact__c, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Document_Name__c,
           Document_Type__c, Id, IsDeleted, LastModifiedById, Legacy_Id__c, Name,
           Original_File_Name__c, OwnerId, RecordTypeId, Created_from_lead_conversion__c,
           Document_URL__c, Is_Address_Validated__c, Is_DOB_Validated__c, Is_Name_Validated__c,
           Is_Phone_Validated__c, Is_SSN_Validated__c, Send_Email__c, Status__c, Acceptable_Documents__c,
           Document_Purpose__c, Phone_Check__c, Has_Consented__c,
           Active__c, Consent_Source__c, POA_Address__c,
           POA_Email__c, POA_First_Name__c, POA_Last_Name__c, POA_Phone__c, Prior_Remediation_Consent_List__c,
           Remediation_Consent_Template__c
    FROM [salesforce].[Customer_Document__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_evaluation_source_query(comparison_date):
    return f"""
    SELECT Accent_Notes__c, Accent_s_Impacted_Captioning__c, Accuracy__c, AccuracyExcludingDragonErrors__c,
           Agent__c, AgentNumber__c, ApproximateDragonErrors__c, AudioIssues__c, Background_Conversation__c,
           Call_Type_Notes__c, Call_Types_SAM__c, CallbackNumber__c, CalledNumber__c, CallType__c,
           Correct_Category_Selected__c, CreatedById, CreatedDate, Customer_view_Experience__c,
           Dashvue_Accuracy__c, Device__c, Different_Language__c, Evaluation_Status__c, EvaluationScript__c,
           Half_point_words__c, Hang_Ups__c, Id, Impact_to_Customer__c, Impact_to_Customer_Notes__c,
           IsDeleted, LastModifiedById, Legacy_ID__c, Macros_Voice_Shortcuts__c, MonitorSessionID__c,
           Name, Notes__c, Other_Observations__c, OwnerId, Pace_of_Call__c, Pace_of_Call_Notes__c,
           PR_Filed__c, Problem_reporting_notes__c, Procedure_Notes__c, Provider__c, RecordTypeId,
           Remote_Errors__c, Remote_Evaluator__c, Remote_Script_Number__c, Remote_Total_Errors__c,
           ScriptTotalWords__c, Silence_Mid_Call__c, SOS__c, Text_Clumping_Notes__c, TextClumping__c,
           Total_Words_Displayed__c, TotalVerbatim__c, TotalWords__c, Transfers__c, VoiceWordsAdded__c,
           WordsAdded__c, WordsChanged__c, WordsOmitted__c
    FROM [SalesForce].[dbo].[SF_Evaluation__c]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_evaluation_target_query(comparison_date):
    return f"""
    SELECT Accent_Notes__c, Accent_s_Impacted_Captioning__c, Accuracy__c, AccuracyExcludingDragonErrors__c,
           Agent__c, AgentNumber__c, ApproximateDragonErrors__c, AudioIssues__c, Background_Conversation__c,
           Call_Type_Notes__c, Call_Types_SAM__c, CallbackNumber__c, CalledNumber__c, CallType__c,
           Correct_Category_Selected__c, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Customer_view_Experience__c,
           Dashvue_Accuracy__c, Device__c, Different_Language__c, Evaluation_Status__c, EvaluationScript__c,
           Half_point_words__c, Hang_Ups__c, Id, Impact_to_Customer__c, Impact_to_Customer_Notes__c,
           IsDeleted, LastModifiedById, Legacy_ID__c, Macros_Voice_Shortcuts__c, MonitorSessionID__c,
           Name, Notes__c, Other_Observations__c, OwnerId, Pace_of_Call__c, Pace_of_Call_Notes__c,
           PR_Filed__c, Problem_reporting_notes__c, Procedure_Notes__c, Provider__c, RecordTypeId,
           Remote_Errors__c, Remote_Evaluator__c, Remote_Script_Number__c, Remote_Total_Errors__c,
           ScriptTotalWords__c, Silence_Mid_Call__c, SOS__c, Text_Clumping_Notes__c, TextClumping__c,
           Total_Words_Displayed__c, TotalVerbatim__c, TotalWords__c, Transfers__c, VoiceWordsAdded__c,
           WordsAdded__c, WordsChanged__c, WordsOmitted__c
    FROM [salesforce].[Evaluation__c]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_opportunity_source_query(comparison_date):
    return f"""
    SELECT AccountId, Amount, Budget_Confirmed__c, CampaignId, Case__c, Contact__c, ContractId,
           CreatedById, CreatedDate, CUCM_Version__c, Deployment_Status__c, Description,
           Discovery_Completed__c, Equipment_Used__c, Estimated_Expanded_Monthly_Minutes__c,
           Estimated_Expansion_Users__c, Estimated_Initial_Monthly_Minutes__c, Expansion_status__c,
           ExpectedRevenue, Feedback__c, Feedback_Comments__c, Fiscal, FiscalQuarter, FiscalYear,
           ForecastCategory, ForecastCategoryName, HasOpenActivity, HasOpportunityLineItem, HasOverdueTask,
           Id, Inside_Sales_Rep__c, IsClosed, IsDeleted, IsPrivate, IsWon, LastModifiedById, LeadSource,
           Legacy_ID__c, Loss_Reason__c, Name, NextStep, Number_of_Initial_Users__c, OwnerId,
           Pricebook2Id, Probability, Reason__c, Reason_Comments__c, Reason_Detail__c, RecordTypeId,
           ROI_Analysis_Completed__c, Service_Request_Status__c, SR_Completed_By__c, SR_Dossier_ContactId__c,
           SR_Id__c, StageName, SyncedQuoteId, Terms_of_Service__c, TotalOpportunityQuantity,
           Type, utm_campaign__c, utm_content__c, utm_medium__c, utm_source__c, utm_term__c,
           Winning_Competitor__c, Work_Order__c, ContactId, GACLIENTID__c, GATRACKID__c, GAUSERID__c,
           GCLID__c, INVOCA_FOR_SF__TrackingNumber__c, LastAmountChangedHistoryId, PushCount
    FROM [SalesForce].[dbo].[SF_Opportunity]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_opportunity_target_query(comparison_date):
    return f"""
    SELECT AccountId, Amount, Budget_Confirmed__c, CampaignId, Case__c, Contact__c, ContractId,
           CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           CUCM_Version__c, Deployment_Status__c, Description,
           Discovery_Completed__c, Equipment_Used__c, Estimated_Expanded_Monthly_Minutes__c,
           Estimated_Expansion_Users__c, Estimated_Initial_Monthly_Minutes__c, Expansion_status__c,
           ExpectedRevenue, Feedback__c, Feedback_Comments__c, Fiscal, FiscalQuarter, FiscalYear,
           ForecastCategory, ForecastCategoryName, HasOpenActivity, HasOpportunityLineItem, HasOverdueTask,
           Id, Inside_Sales_Rep__c, IsClosed, IsDeleted, IsPrivate, IsWon, LastModifiedById, LeadSource,
           Legacy_ID__c, Loss_Reason__c, Name, NextStep, Number_of_Initial_Users__c, OwnerId,
           Pricebook2Id, Probability, Reason__c, Reason_Comments__c, Reason_Detail__c, RecordTypeId,
           ROI_Analysis_Completed__c, Service_Request_Status__c, SR_Completed_By__c, SR_Dossier_ContactId__c,
           SR_Id__c, StageName, SyncedQuoteId, Terms_of_Service__c, TotalOpportunityQuantity,
           Type, utm_campaign__c, utm_content__c, utm_medium__c, utm_source__c, utm_term__c,
           Winning_Competitor__c, Work_Order__c, ContactId, GACLIENTID__c, GATRACKID__c, GAUSERID__c,
           GCLID__c, INVOCA_FOR_SF__TrackingNumber__c, LastAmountChangedHistoryId, PushCount
    FROM [salesforce].[Opportunity]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_task_source_query(comparison_date):
    return f"""
    SELECT AccountId, CallDisposition, CallDurationInSeconds, CallObject, CallType, CreatedById,
           CreatedDate, Description, Id, IsArchived, IsClosed, IsDeleted, IsHighPriority, IsRecurrence,
           IsReminderSet, LastModifiedById, Legacy_Account_Id__c, Legacy_Event_ID__c, Legacy_Task_ID__c,
           Legacy_Task_Id_Recurring__c, Legacy_WhatId__c, Legacy_WhoId__c, OwnerId, Priority,
           rcsfl__Call_Recording__c, rcsfl__CALL_UNIQUE_ID__c, rcsfl__CALL_UUID__c, rcsfl__key__c,
           rcsfl__RC_Logging_Type__c, rcsfl__Recording_Information__c, RecurrenceActivityId,
           RecurrenceDayOfMonth, RecurrenceDayOfWeekMask, RecurrenceInstance, RecurrenceInterval,
           RecurrenceMonthOfYear, RecurrenceRegeneratedType, RecurrenceTimeZoneSidKey, RecurrenceType, Status,
           Subject, TaskSubtype, Type, WhatCount, WhatId, WhoCount, WhoId, Call_Disposition__c,
           isPCFApprovalFax__c, Call_Completed_Time__c, Call_Confirmation_Details__c,
           Confirmation_Call_Completed__c, INVOCA_FOR_SF__Invoca_Call_Log__c,
           INVOCA_FOR_SF__Invoca_Detail__c, maps__BaseObjectId__c, maps__LayerId__c, maps__WA_AdvRouteWaypoint__c,
           Number_Dialed__c, Skill_Name__c, TaskWhoIds
    FROM [SalesForce].[dbo].[SF_Task]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_task_target_query(comparison_date):
    return f"""
    SELECT AccountId, CallDisposition, CallDurationInSeconds, CallObject, CallType, CreatedById,
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Description, Id, IsArchived, IsClosed, IsDeleted, IsHighPriority, IsRecurrence,
           IsReminderSet, LastModifiedById, Legacy_Account_Id__c, Legacy_Event_ID__c, Legacy_Task_ID__c,
           Legacy_Task_Id_Recurring__c, Legacy_WhatId__c, Legacy_WhoId__c, OwnerId, Priority,
           rcsfl__Call_Recording__c, rcsfl__CALL_UNIQUE_ID__c, rcsfl__CALL_UUID__c, rcsfl__key__c,
           rcsfl__RC_Logging_Type__c, rcsfl__Recording_Information__c, RecurrenceActivityId,
           RecurrenceDayOfMonth, RecurrenceDayOfWeekMask, RecurrenceInstance, RecurrenceInterval,
           RecurrenceMonthOfYear, RecurrenceRegeneratedType, RecurrenceTimeZoneSidKey, RecurrenceType, Status,
           Subject, TaskSubtype, Type, WhatCount, WhatId, WhoCount, WhoId, Call_Disposition__c,
           isPCFApprovalFax__c, Call_Completed_Time__c, Call_Confirmation_Details__c,
           Confirmation_Call_Completed__c, INVOCA_FOR_SF__Invoca_Call_Log__c,
           INVOCA_FOR_SF__Invoca_Detail__c, maps__BaseObjectId__c, maps__LayerId__c, maps__WA_AdvRouteWaypoint__c,
           Number_Dialed__c, Skill_Name__c, TaskWhoIds
    FROM [salesforce].[Task]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_case_source_query(comparison_date):
    return f"""
    SELECT AccountId, Activity_Created__c, AssetId, Audiologist_Business__c, Audiologist_City__c,
           Audiologist_Email__c, Audiologist_First_Name__c, Audiologist_Last_Name__c, Audiologist_Phone__c,
           Audiologist_State__c, Audiologist_Street__c, Audiologist_Title__c, Audiologist_Zip__c, Browser__c,
           BusinessHoursId, Case_Comment_Created__c, Case_Origin_Detail__c, CaseNumber, Category__c,
           Category_Item__c, Category_Item_Detail__c, Cause__c, Cause_Comments__c, Cause_Sub_Category__c,
           Comments, Contact_Attempts__c, Contact_State__c, ContactEmail, ContactFax, ContactId, ContactMobile,
           ContactName__c, ContactPhone, CreatedById, CreatedDate, Customer_City__c, Customer_Document_Id__c,
           Customer_Email__c, Customer_First_Name__c, Customer_Last_Name__c, Customer_Phone2__c, Customer_Phone__c,
           Customer_Source__c, Customer_State__c, Customer_Street__c, Customer_Zip__c, Description, Device__c,
           DeviceModel__c, Duration_Alert_Age_minutes__c, Duration_Refresh__c, Email__c, Email_Attempt__c,
           Emails_Sent__c, Fax_Status__c, Fax_Success__c, Faxes_Sent__c, Feedback__c, Feedback_Comments__c,
           Follow_up_survey_completed__c, Health_Care_Professional__c, Id, Instructions_Attachment_Id__c, IsClosed,
           IsClosedOnCreate, IsDeleted, IsEscalated, Labor_Source__c, LastModifiedById, Latest_PCF_Approval_Status__c,
           Lead__c, Lead_Source__c, Legacy_Case_ID__c, Legacy_Case_Number__c, Match_Type__c, MRF_Attachment_Id__c,
           MRF_ContentVersion_Id__c, Next_Step_Description__c, Observed_Issue_Category__c, Observed_Issue_Comments__c,
           Observed_Issue_Detail__c, Observed_Issue_Sub_Category__c, Opportunity__c, Origin, OwnerId, ParentId,
           Patient_Name__c, PCF_Attachment_Id__c, PCF_Signed_Attachment_Id__c, Phone__c, Potential_Contact__c,
           Priority, PriorityFlag__c, Product__c, Product_comments__c, Reason, Reason__c, Reason_Comments__c,
           Reason_Detail__c, RecordTypeId, Refund_Requested__c, Related_Asset_Identifier__c, Replacement_Required__c,
           Reported_Device_Condition__c, Reported_Issue_Category__c, Reported_Issue_Sub_Category__c, Resolution_Action__c,
           Resolution_Action_Comments__c, Resolution_Category__c, Resolution_Category_Item__c,
           Resolution_Category_Item_Detail__c, Resolution_Sub_Category__c, RMA_Number__c, RMA_Type__c,
           Sendnotificationemailtocontact__c, Service_Request_Status__c, Sfax_Incoming_Id__c, Sfax_Queue_Id__c,
           Signature_Status__c, Silanis_Id__c, Silanis_Signing_URL__c, Silanis_Status__c, SourceId, SR_Completed_By__c,
           SR_Dossier_ContactId__c, SR_Id__c, Status, Status__c, SubCategory__c, Subject, SuppliedCompany,
           SuppliedEmail, SuppliedName, SuppliedPhone, Terms_Of_Service__c, Title__c, Triage_Category__c,
           Triage_Category_Item__c, Triage_Category_Item_Detail__c, Triage_Description__c, Triage_Device_Condition__c,
           Triage_Sub_Category__c, Type, Work_Order__c, Work_Order_Id__c, Case_Age_in_Days__c, CCPA_Rejected_Reason__c,
           CCPA_Request_Status__c, Comment__c, Delivery_Method__c, Identity_Verified__c, Last_4_of_SSN__c,
           Last_Communication_Via__c, PCF_Approval_Fax__c, Purpose_of_Request__c, Reported_Issue_Comments__c,
           Residential_Address_No_P_O_Boxes__c, Total_Attempts_Calls_Emails_Faxes__c, Answering_Machine__c, Asset_1__c,
           Asset_1_Last_Check_in__c, Asset_1_Product_Name__c, Asset_2__c, Asset_2_Last_Check_in__c,
           Asset_2_Product_Name__c, Asset_3__c, Asset_3_Last_Check_in__c, Asset_3_Product_Name__c, Asset_4__c,
           Asset_4_Last_Check_in__c, Asset_4_Product_Name__c, Assist_Process__c, Attempt_1__c, Attempt_1_Comments__c,
           Attempt_2__c, Attempt_2_Comments__c, Attempt_3__c, Attempt_3_Comments__c, Attempt_4__c,
           Attempt_4_Comments__c, Attempt_5__c, Attempt_5_Comments__c, Audio_confirmed__c, Auto_Closed_Case__c,
           Bulk_Updated__c, BW_Order_Number__c, Captioner_ID__c, CC_Voice_Number__c, Changed_Field_List__c,
           Confirmed_Registered_User__c, Connection_Type__c, Consent_Form__c, Contact_Mailing_Address__c,
           Customer_Has_HCP__c, Customer_Satisfaction__c, Dialer_Failed_Reason__c, Dialer_Status__c, End_Point_s__c,
           Former_CC_Voice_Number__c, HCP_Type__c, Is_Batch_Updated__c, Is_Contact_Deactivated__c, Is_Retention_Case__c,
           Language, MasterRecordId, Medical_Release_Form__c, MRF_On_File__c, No_Secondary_User__c,
           Number_of_Active_Assets__c, Open_Retention_Case__c, Other_Questions_Details__c, Part_Number__c,
           PCF_On_File__c, Primary_Resolution_Action__c, Primary_Root_Cause__c, RC_Transcript__c,
           Reason_for_Contact__c, Reason_for_Contact_Detail__c, Reason_for_Contact_Summary__c, Related_Jira_Known_Issue__c,
           Relation_to_the_Company__c, Resolution_Detail__c, Retention_Category__c, Retention_Closed_Case__c,
           Retention_Control_Group__c, Retention_Reason__c, Retention_Resolution__c, RMA_Reason__c,
           Root_Cause_Summary__c, Secondary_Resolution_Action__c, Secondary_Root_Cause__c, Submitted_City__c,
           Submitted_State__c, Submitted_Street__c, Submitted_Zip_Code__c, SW_Version__c, Technician__c,
           Tertiary_Resolution_Action__c, Tertiary_Root_Cause__c, Test_Retention_Control_Group__c,
           Known_SW_or_Hardware_Issue__c, Dialer_Attempts__c, Is_Certified_in_30_Days__c, End_Point__c
    FROM [SalesForce].[dbo].[SF_Case]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_case_target_query(comparison_date):
    return f"""
    SELECT AccountId, Activity_Created__c, AssetId, Audiologist_Business__c, Audiologist_City__c,
           Audiologist_Email__c, Audiologist_First_Name__c, Audiologist_Last_Name__c, Audiologist_Phone__c,
           Audiologist_State__c, Audiologist_Street__c, Audiologist_Title__c, Audiologist_Zip__c, Browser__c,
           BusinessHoursId, Case_Comment_Created__c, Case_Origin_Detail__c, CaseNumber, Category__c,
           Category_Item__c, Category_Item_Detail__c, Cause__c, Cause_Comments__c, Cause_Sub_Category__c,
           Comments, Contact_Attempts__c, Contact_State__c, ContactEmail, ContactFax, ContactId, ContactMobile,
           ContactName__c, ContactPhone, CreatedById, 
           CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Customer_City__c, Customer_Document_Id__c,
           Customer_Email__c, Customer_First_Name__c, Customer_Last_Name__c, Customer_Phone2__c, Customer_Phone__c,
           Customer_Source__c, Customer_State__c, Customer_Street__c, Customer_Zip__c, Description, Device__c,
           DeviceModel__c, Duration_Alert_Age_minutes__c, Duration_Refresh__c, Email__c, Email_Attempt__c,
           Emails_Sent__c, Fax_Status__c, Fax_Success__c, Faxes_Sent__c, Feedback__c, Feedback_Comments__c,
           Follow_up_survey_completed__c, Health_Care_Professional__c, Id, Instructions_Attachment_Id__c, IsClosed,
           IsClosedOnCreate, IsDeleted, IsEscalated, Labor_Source__c, LastModifiedById, Latest_PCF_Approval_Status__c,
           Lead__c, Lead_Source__c, Legacy_Case_ID__c, Legacy_Case_Number__c, Match_Type__c, MRF_Attachment_Id__c,
           MRF_ContentVersion_Id__c, Next_Step_Description__c, Observed_Issue_Category__c, Observed_Issue_Comments__c,
           Observed_Issue_Detail__c, Observed_Issue_Sub_Category__c, Opportunity__c, Origin, OwnerId, ParentId,
           Patient_Name__c, PCF_Attachment_Id__c, PCF_Signed_Attachment_Id__c, Phone__c, Potential_Contact__c,
           Priority, PriorityFlag__c, Product__c, Product_comments__c, Reason, Reason__c, Reason_Comments__c,
           Reason_Detail__c, RecordTypeId, Refund_Requested__c, Related_Asset_Identifier__c, Replacement_Required__c,
           Reported_Device_Condition__c, Reported_Issue_Category__c, Reported_Issue_Sub_Category__c, Resolution_Action__c,
           Resolution_Action_Comments__c, Resolution_Category__c, Resolution_Category_Item__c,
           Resolution_Category_Item_Detail__c, Resolution_Sub_Category__c, RMA_Number__c, RMA_Type__c,
           Sendnotificationemailtocontact__c, Service_Request_Status__c, Sfax_Incoming_Id__c, Sfax_Queue_Id__c,
           Signature_Status__c, Silanis_Id__c, Silanis_Signing_URL__c, Silanis_Status__c, SourceId, SR_Completed_By__c,
           SR_Dossier_ContactId__c, SR_Id__c, Status, Status__c, SubCategory__c, Subject, SuppliedCompany,
           SuppliedEmail, SuppliedName, SuppliedPhone, Terms_Of_Service__c, Title__c, Triage_Category__c,
           Triage_Category_Item__c, Triage_Category_Item_Detail__c, Triage_Description__c, Triage_Device_Condition__c,
           Triage_Sub_Category__c, Type, Work_Order__c, Work_Order_Id__c, Case_Age_in_Days__c, CCPA_Rejected_Reason__c,
           CCPA_Request_Status__c, Comment__c, Delivery_Method__c, Identity_Verified__c, Last_4_of_SSN__c,
           Last_Communication_Via__c, PCF_Approval_Fax__c, Purpose_of_Request__c, Reported_Issue_Comments__c,
           Residential_Address_No_P_O_Boxes__c, Total_Attempts_Calls_Emails_Faxes__c, Answering_Machine__c, Asset_1__c,
           Asset_1_Last_Check_in__c, Asset_1_Product_Name__c, Asset_2__c, Asset_2_Last_Check_in__c,
           Asset_2_Product_Name__c, Asset_3__c, Asset_3_Last_Check_in__c, Asset_3_Product_Name__c, Asset_4__c,
           Asset_4_Last_Check_in__c, Asset_4_Product_Name__c, Assist_Process__c, Attempt_1__c, Attempt_1_Comments__c,
           Attempt_2__c, Attempt_2_Comments__c, Attempt_3__c, Attempt_3_Comments__c, Attempt_4__c,
           Attempt_4_Comments__c, Attempt_5__c, Attempt_5_Comments__c, Audio_confirmed__c, Auto_Closed_Case__c,
           Bulk_Updated__c, BW_Order_Number__c, Captioner_ID__c, CC_Voice_Number__c, Changed_Field_List__c,
           Confirmed_Registered_User__c, Connection_Type__c, Consent_Form__c, Contact_Mailing_Address__c,
           Customer_Has_HCP__c, Customer_Satisfaction__c, Dialer_Failed_Reason__c, Dialer_Status__c, End_Point_s__c,
           Former_CC_Voice_Number__c, HCP_Type__c, Is_Batch_Updated__c, Is_Contact_Deactivated__c, Is_Retention_Case__c,
           Language, MasterRecordId, Medical_Release_Form__c, MRF_On_File__c, No_Secondary_User__c,
           Number_of_Active_Assets__c, Open_Retention_Case__c, Other_Questions_Details__c, Part_Number__c,
           PCF_On_File__c, Primary_Resolution_Action__c, Primary_Root_Cause__c, RC_Transcript__c,
           Reason_for_Contact__c, Reason_for_Contact_Detail__c, Reason_for_Contact_Summary__c, Related_Jira_Known_Issue__c,
           Relation_to_the_Company__c, Resolution_Detail__c, Retention_Category__c, Retention_Closed_Case__c,
           Retention_Control_Group__c, Retention_Reason__c, Retention_Resolution__c, RMA_Reason__c,
           Root_Cause_Summary__c, Secondary_Resolution_Action__c, Secondary_Root_Cause__c, Submitted_City__c,
           Submitted_State__c, Submitted_Street__c, Submitted_Zip_Code__c, SW_Version__c, Technician__c,
           Tertiary_Resolution_Action__c, Tertiary_Root_Cause__c, Test_Retention_Control_Group__c,
           Known_SW_or_Hardware_Issue__c, Dialer_Attempts__c, Is_Certified_in_30_Days__c, End_Point__c
    FROM [salesforce].[Case]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_order_item_source_query(comparison_date):
    return f"""
    SELECT CreatedById, CreatedDate, Description, Id, IsDeleted, Item_Code__c,
           Item_Name__c, LastModifiedById, Legacy_CreatedById__c, Legacy_ID__c, Order_Line_Item_Status__c,
           OrderId, OrderItemNumber, OriginalOrderItemId, PricebookEntryId, Product2Id, Product__c,
           QuoteLineItemId, Serial_Number__c, Tracking_Number__c, Payment_Status__c,
           Refund_Amount__c, Refund_Reason__c, Refund_Reason_Comments__c, RMA_Status__c
    FROM [SalesForce].[dbo].[SF_OrderItem]
    WHERE CAST(CreatedDate AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_order_item_target_query(comparison_date):
    return f"""
    SELECT CreatedById, CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS datetime) AS CreatedDate, 
           Description, Id, IsDeleted, Item_Code__c,
           Item_Name__c, LastModifiedById, Legacy_CreatedById__c, Legacy_ID__c, Order_Line_Item_Status__c,
           OrderId, OrderItemNumber, OriginalOrderItemId, PricebookEntryId, Product2Id, Product__c,
           QuoteLineItemId, Serial_Number__c, Tracking_Number__c, Payment_Status__c,
           Refund_Amount__c, Refund_Reason__c, Refund_Reason_Comments__c, RMA_Status__c
    FROM [salesforce].[OrderItem]
    WHERE CAST(CONVERT(datetimeoffset, CreatedDate) AT TIME ZONE 'Pacific Standard Time' AS DATE) = '{comparison_date}'
    ORDER BY Id
    """


def get_sf_recordtype_data(table_name):
    return f"""
    SELECT [Id]
      ,[Name]
      ,[SobjectType]
      ,[CreatedDate]
      ,[LastModifiedDate]
    FROM {table_name}
        """


def get_sf_asset_data(table_name):
    return f"""
    SELECT [Id]
      ,[ContactId]
      ,[AccountId]
      ,[RootAssetId]
      ,[Product2Id]
      ,[ProductCode]
      ,[CreatedDate]
      ,[CreatedById]
      ,[LastModifiedById]
      ,[Name]
      ,[Description]
      ,[OwnerId]
      ,[RecordTypeId]
      ,[CB_userID__c]
      ,[CC_Voice_Number__c]
      ,[DateCreated__c]
      ,[Deleted_Date__c]
      ,[Device_Deactivation_Reason__c]
      ,[Identifier__c]
      ,[Number__c]
      ,[Type__c]
  FROM 
   (

   select * from {table_name}  where AccountId != '001f400000kT1MsAAK'
   ) a

   where Device_Deactivation_Reason__c != 'Triage'
  order by Id
    """


def get_sf_datewise_count_utc_to_pst(table_name, column_name):
    return f"""
    select count(*)  {column_name},
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE) CreatedDate
	 FROM (SELECT *,
         ROW_NUMBER() OVER (PARTITION BY Id ORDER BY _watermark) AS rn
     FROM {table_name}
    ) a
      where a.rn = 1
    group by 
	CAST(CAST(CreatedDate AS datetime) AT TIME ZONE 'UTC' AT TIME ZONE 'Pacific Standard Time' AS DATE)
    order by 
	CreatedDate
    """


def get_sf_datewise_count(table_name, column_name):
    return f"""
    select count(*)  {column_name},
    cast(CreatedDate as date) CreatedDate
	 FROM (SELECT *,
         ROW_NUMBER() OVER (PARTITION BY Id ORDER BY _watermark) AS rn
     FROM {table_name}
    ) a
      where a.rn = 1
    group by 
    group by cast(CreatedDate as date)
    order by cast(CreatedDate as date)
    """


def get_sf_history_datewise_target(table_name, column_name):
    return f"""
    select count(*)  {column_name},
    cast(CreatedDate as date) CreatedDate
    from {table_name} where CreatedDate >= '2023-12-08'
    group by cast(CreatedDate as date)
    order by cast(CreatedDate as date)
    """


def get_sf_contact_data(table_name):
    return f"""
    SELECT [Id]
      ,[AccountId]
      ,[LastName]
      ,[FirstName]
      ,[RecordTypeId]
      ,[Phone]
      ,[MobilePhone]
      ,[HomePhone]
      ,[OtherPhone]
      ,[Email]
      ,[LeadSource]
      ,[OwnerId]
      ,[CreatedDate]
      ,[CreatedById]
      ,[LastModifiedDate]
      ,[LastModifiedById]
      ,[SystemModstamp]
      ,[Active__c]
      ,[Business_Phone__c]
      ,[CC_Voice_Number__c]
      ,[Campaign__c]
      ,[Deactivated_Date__c]
      ,[Deactivated__c]
      ,[Last_Check_in__c]
      ,[Qualified__c]
      ,[Region__c]
      ,[Type__c]
      ,[CB_userID__c]
      ,[DateCreated__c]
      ,[TRS_URD_ID__c]
      ,[Certified_On__c]
      ,[ContactID__c]
  FROM {table_name}
  where cast(CreatedDate as date) BETWEEN '2025-06-01' AND '2025-06-30'
  order by Id
"""


def get_sf_assethistory_data(table_name):
    return f"""
      SELECT [Id]
      ,[AssetId]
      ,[CreatedById]
      ,[CreatedDate]
      ,[Field]
      ,[DataType]
      ,[OldValue]
      ,[NewValue]
  FROM {table_name}
  where cast(CreatedDate as date) BETWEEN '2025-06-01' AND '2025-06-30'
  order by Id"""


def get_sf_contacthistory_data(table_name):
    return f"""  SELECT [Id]
      ,[ContactId]
      ,[CreatedById]
      ,[CreatedDate]
      ,[Field]
      ,[Datatype]
      ,[OldValue]
      ,[NewValue]
  FROM {table_name}
    where cast(CreatedDate as date) = '2025-06-01'
  order by Id"""


def get_sf_contacthistory_data_target(table_name):
    return f"""  SELECT [Id]
      ,[ContactId]
      ,[CreatedById]
      ,[CreatedDate]
      ,[Field]
      ,[DataType] as [Datatype]
      ,[OldValue]
      ,[NewValue]
  FROM {table_name}
    where cast(CreatedDate as date) = '2025-06-01'
  order by Id"""


def get_refAreaCode_data(table_name):
    return f"""
    SELECT [NPA]
      ,[NPAType]
      ,[Assignable]
      ,[Explanation]
      ,[Reserved]
      ,[Assigned]
      ,[AssignedDate]
      ,[NPAUse]
      ,[Service]
      ,[Location]
      ,[Country]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [NPA]
    """


def get_refCountryCode_data(table_name):
    return f"""
    SELECT [CountryCode]
      ,[CountryName]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [CountryCode]
    """


def get_refEmailGroup_data(table_name):
    return f"""
    SELECT [EmailDomain]
      ,[EamilDomainDescription]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [EmailDomain] ASC , [SourceCreateDate] ASC
    """


def get_refEmployeePhoneNumber_data(table_name):
    return f"""
    SELECT [PhoneNumber]
      ,[ValidFrom]
      ,[ValidThru]
    FROM {table_name}
    ORDER BY [PhoneNumber]
    """


def get_refExternalIPAddress_data(table_name):
    return f"""
    SELECT [GroupPrefix]
      ,[OCT1]
      ,[OCT2]
      ,[OCT3]
      ,[OCT4]
      ,[StartSuffix]
      ,[EndSuffix]
      ,[LocationCode]
      ,[LocationName]
      ,[LocationID]
      ,[DateActive]
      ,[DateInactive]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [GroupPrefix]
    """


def get_refInternalUserFilter_data(table_name):
    return f"""
    SELECT [UserID]
      ,[ESN]
      ,[DateActive]
      ,[DateInactive]
      ,[InternalUserDescription]
      ,[InternalUserComments]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [UserID]
    """


def get_refInternationalCallCodes_data(table_name):
    return f"""
    SELECT [CallCode]
      ,[Country]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [CallCode]
    """


def get_refInternationalTollFree_data(table_name):
    return f"""
    SELECT [PhoneNumber]
      ,[PhoneNumberType]
      ,[PhoneNumberDescription]
      ,[SourceCreateDate]
      ,[SourceModifyDate] FROM {table_name}
    ORDER BY [PhoneNumber]
    """


def get_refInternalIPAddress_data(table_name):
    return f"""
    SELECT [IPGroup]
      ,[FirstOctet]
      ,[SecondOctet]
      ,[OCT1]
      ,[OCT2]
      ,[OCT3]
      ,[OCT4]
      ,[LocationCode]
      ,[LocationName]
      ,[LocationID]
      ,[DateActive]
      ,[DateInactive]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [IPGroup]
    """


def get_refNumberFilter_data(table_name):
    return f"""
    SELECT [PhoneNumber]
      ,[FilterTypeCode]
      ,[FilterTypeName]
      ,[filtertypeid]
      ,[UserInfoCode]
      ,[userinfoname]
      ,[userinfoid]
      ,[UserID]
      ,[UserName]
      ,[NumberFilterDescription]
      ,[NumberFilterComments]
      ,cast([DateActive] as Date) [DateActive]
      ,cast([DateInactive] as Date) [DateInactive]
      ,[sourcecreatedate]
      ,[sourcemodifydate]
    FROM {table_name}
    ORDER BY [PhoneNumber]
    """


def get_refReverseFilter_data(table_name):
    return f"""
    SELECT [ConvoID]
      ,[DispositionCode]
      ,[DispositionName]
      ,[DispositionID]
      ,[UserDescription]
      ,[Resubmit]
      ,[UserComments]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [ConvoID]
    """


def get_refUserFilter_data(table_name):
    return f"""
    SELECT [UserID]
      ,[PhoneNumber]
      ,[ESN]
      ,[ConvoID]
      ,[DispCode]
      ,[DispName]
      ,[DispID]
      ,[DateActive]
      ,[DateInactive]
      ,[UserDescription]
      ,[CaseNumber]
      ,[UserComments]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [UserID]
    """


def get_refUserInfo_data(table_name):
    return f"""
    SELECT [UserCode]
      ,[EmployeeID]
      ,[UserTypeCode]
      ,[UserTypeName]
      ,[UserTypeID]
      ,[FirstName]
      ,[LastName]
      ,[Qualified]
      ,[LocationCode]
      ,[LocationName]
      ,[LocationID]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [UserCode]
    """


def get_refEmailAddress_data(table_name):
    return f"""
    SELECT [EmailAddress]
      ,[EmailDescription]
      ,[DateActive]
      ,[DateInactive]
      ,[SourceCreateDate]
      ,[SourceModifyDate]
    FROM {table_name}
    ORDER BY [EmailAddress]
    """


def get_refProblemReport_data(table_name):
    return f"""
    SELECT [ProblemType]
      ,[SessionID]
      ,[OperatorSessionID]
    FROM {table_name}
    WHERE CAST([SourceCreateDate] AS DATE) <= '2025-07-12'
    ORDER BY [SessionID]
    """


def get_RingCentral_AbandonSkill_data(table_name):
    return f"""
    SELECT *
  FROM {table_name}
    """


def get_RingCentral_AgentSkills_data(table_name):
    return f"""
    SELECT *
  FROM {table_name}
    """


def get_RingCentral_AgentStateLog_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_AgentSummary_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_AgentTime_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_AgentTimeTTS_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_AgentTimecard_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_AllAttempts_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_CDR_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_Agents_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_CallDetail_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_CallDetailHistory_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_CallDetail_2_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_CallDetail_2_History_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_Campaigns_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_ContactEndReason_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_ContactTime_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_ContactTimeTTS_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_ExpandedCallDetail_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_ListInventorybyModified_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_Media_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_SkillDetail_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_Skills_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_State_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_RingCentral_Teams_data(table_name):
    return f"""
    SELECT *
    FROM {table_name}
    """


def get_AlternateE911_data(table_name):
    return f"""
    SELECT [ACID]
      ,[PIDFLOenabled]
      ,[PhoneNumber]
      ,[CallerName]
      ,[PreferredLanguage]
      ,[LocationID]
      ,[HouseNo]
      ,[StreetName]
      ,[City]
      ,[State]
      ,[Zip]
    FROM {table_name} Order by PhoneNumber
    """


def get_BillingDataReport_data(table_name):
    return f"""
    SELECT
        AccountNumber,
        CallType,
        CallDestination,
        Duration,
        PerMinRate,
        Amount,
        TierType
    FROM {table_name}
    ORDER BY CallDestination
    """


def get_DisconnectedNumberDetails_data(table_name):
    return f"""
    SELECT
        [PhoneNumber],
        [TNStatus],
        [OrderId],
        [OrderStatus],
        [DisconnectMode],
        [LosingAccount],
        [DisconnectingUser],
        [TelephoneNumberCount]
    FROM {table_name} ORDER BY [PhoneNumber]
    """


def get_Inventory_data(table_name):
    return f"""
    SELECT
        PhoneNumber,
        Source,
        Active
    FROM {table_name}
    ORDER BY PhoneNumber
    """


def get_NewNumberDetails_data(table_name):
    return f"""
    SELECT
        PhoneNumber,
        OrderID
    FROM {table_name}
    ORDER BY PhoneNumber
    """


def get_PhoneNumberDetails_data(table_name):
    return f"""
    SELECT
        PhoneNumber,
        Vendor,
        Account,
        RateCenter,
        State,
        LATA,
        Status
    FROM {table_name}
    ORDER BY PhoneNumber
    """


def get_PortInOrders_data(table_name):
    # Use DISTINCT for target (Bronze) to match the provided query, no DISTINCT for source
    if "Bronze" in table_name:
        return f"""
        SELECT DISTINCT
            PhoneNumber,
            OrderID,
            CompanyName,
            Status,
            Type,
            LosingCarrierSPID,
            AuthorizedPerson
        FROM {table_name}
        ORDER BY PhoneNumber
        """
    else:
        return f"""
        SELECT
            PhoneNumber,
            OrderID,
            CompanyName,
            Status,
            Type,
            LosingCarrierSPID,
            AuthorizedPerson
        FROM {table_name}
        ORDER BY PhoneNumber
        """


def get_PortOutOrders_data(table_name):
    # Use DISTINCT for target (Bronze) to match the provided query, no DISTINCT for source
    if "Bronze" in table_name:
        return f"""
        SELECT DISTINCT
            PhoneNumber,
            OrderId,
            Status,
            LosingAccount
        FROM {table_name}
        ORDER BY PhoneNumber
        """
    else:
        return f"""
        SELECT
            PhoneNumber,
            OrderId,
            Status,
            LosingAccount
        FROM {table_name}
        ORDER BY PhoneNumber
        """


def get_UPS_QuantumView_Delivery_data(table_name):
    return f"""
    SELECT DISTINCT
        PackageReferenceNumber,
        ShipmentReferenceNumber,
        ShipperNumber,
        TrackingNumber,
        Date,
        Time,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision2,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision1,
        ActivityLocation_AddressArtifactFormat_CountryCode,
        DeliveryLocation_AddressArtifactFormat_StreetNumberLow,
        DeliveryLocation_AddressArtifactFormat_StreetName,
        DeliveryLocation_AddressArtifactFormat_StreetType,
        DeliveryLocation_AddressArtifactFormat_PoliticalDivision2,
        DeliveryLocation_AddressArtifactFormat_PoliticalDivision1,
        DeliveryLocation_AddressArtifactFormat_CountryCode,
        DeliveryLocation_AddressArtifactFormat_PostcodePrimaryLow,
        DeliveryLocation_Description,
        BillToAccount_Option,
        BillToAccount_Number,
        DeliveryLocation_AddressArtifactFormat_StreetPrefix,
        DeliveryLocation_AddressArtifactFormat_AddressExtendedInformation_Type,
        DeliveryLocation_AddressArtifactFormat_AddressExtendedInformation_Low,
        LastPickupDate,
        AccessPointLocationID,
        DeliveryLocation_AddressArtifactFormat_ConsigneeName,
        DeliveryLocation_SignedForByName,
        DeliveryLocation_AddressArtifactFormat_StreetSuffix
    FROM {table_name}
    WHERE CAST(Created_DTTM AS DATE) < CAST(GETDATE() AS DATE)
    """


def get_UPS_QuantumView_Exception_data(table_name):
    return f"""
    SELECT DISTINCT
        PackageReferenceNumber,
        ShipmentReferenceNumber,
        ShipperNumber,
        TrackingNumber,
        Date,
        Time,
        ReasonCode,
        ReasonDescription,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision2,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision1,
        ActivityLocation_AddressArtifactFormat_CountryCode,
        BillToAccount_Option,
        BillToAccount_Number,
        RescheduledDeliveryDate,
        Resolution_Code,
        Resolution_Description,
        RescheduledDeliveryTime,
        UpdatedAddress_ConsigneeName,
        UpdatedAddress_StreetNumberLow,
        UpdatedAddress_StreetName,
        UpdatedAddress_StreetType,
        UpdatedAddress_AddressExtendedInformation,
        UpdatedAddress_PoliticalDivision2,
        UpdatedAddress_PoliticalDivision1,
        UpdatedAddress_CountryCode,
        UpdatedAddress_PostcodePrimaryLow,
        StatusCode,
        AccessPointLocationID,
        PackageReferenceNumber_Number,
        PackageReferenceNumber_Value,
        ShipmentReferenceNumber_Number,
        ShipmentReferenceNumber_Value,
        UpdatedAddress_StreetPrefix,
        UpdatedAddress_AddressExtendedInformation_Type,
        UpdatedAddress_AddressExtendedInformation_Low
    FROM {table_name}
    WHERE CAST(Created_DTTM AS DATE) < CAST(GETDATE() AS DATE)
    """


def get_UPS_QuantumView_Generic_data(table_name):
    return f"""
    SELECT DISTINCT
        FileName,
        CAST(Created_DTTM AS DATE) AS CreatedDate,
        ShipperNumber,
        TrackingNumber,
        Date,
        Time,
        ScheduledDeliveryDate,
        ScheduledDeliveryTime,
        RescheduledDeliveryDate,
        PackageReferenceNumber,
        ShipmentReferenceNumber,
        PackageReferenceNumber_Number,
        PackageReferenceNumber_Value,
        ShipmentReferenceNumber_Number,
        ShipmentReferenceNumber_Value,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision2,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision1,
        ActivityLocation_AddressArtifactFormat_CountryCode,
        BillToAccount_Option,
        BillToAccount_Number,
        ActivityType,
        Activity_Date,
        Activity_Time,
        Service_Code
    FROM {table_name}
    ORDER BY TrackingNumber
    """


def get_UPS_QuantumView_Manifest_data(table_name):
    return f"""
    SELECT DISTINCT
        ReferenceNumber,
        PickupDate,
        ScheduledDeliveryDate,
        ScheduledDeliveryTime,
        DocumentsOnly,
        ShipmentChargeType,
        LeadShipmentTrackingNumber,
        PackageCount,
        Shipper_Name,
        Shipper_ShipperNumber,
        Shipper_Address_AddressLine1,
        Shipper_Address_AddressLine2,
        Shipper_Address_City,
        Shipper_Address_StateProvinceCode,
        Shipper_Address_PostalCode,
        Shipper_Address_CountryCode,
        ShipTo_AttentionName,
        ShipTo_PhoneNumber,
        ShipTo_Address_ConsigneeName,
        ShipTo_Address_AddressLine1,
        ShipTo_Address_City,
        ShipTo_Address_StateProvinceCode,
        ShipTo_Address_PostalCode,
        ShipTo_Address_CountryCode,
        Service_Code,
        Package_Activity_Date,
        Package_Activity_Time,
        Package_Description,
        Package_Dimensions_Length,
        Package_Dimensions_Width,
        Package_Dimensions_Height,
        Package_DimensionalWeight_UnitOfMeasurement_Code,
        Package_DimensionalWeight_Weight,
        Package_PackageWeight_Weight,
        Package_TrackingNumber,
        Package_ReferenceNumber,
        Package_PackageServiceOptions_COD,
        BillToAccount_Option,
        BillToAccount_Number,
        ShipTo_Address_AddressLine2,
        ReferenceNumber_Number,
        ReferenceNumber_Value,
        Package_ReferenceNumber_Number,
        Package_ReferenceNumber_Value,
        PackageReferenceNumber,
        ShipmentReferenceNumber,
        PackageReferenceNumber_Number,
        PackageReferenceNumber_Value,
        ShipmentReferenceNumber_Number,
        ShipmentReferenceNumber_Value,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision2,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision1,
        ActivityLocation_AddressArtifactFormat_CountryCode
    FROM {table_name}
    WHERE CAST(Created_DTTM AS DATE) < CAST(GETDATE() AS DATE)
    """


def get_UPS_QuantumView_Origin_data(table_name):
    return f"""
    SELECT DISTINCT
        FileName,
        CAST(Created_DTTM AS DATE) AS CreatedDate,
        ReferenceNumber,
        PickupDate,
        ScheduledDeliveryDate,
        ScheduledDeliveryTime,
        DocumentsOnly,
        ShipmentChargeType,
        LeadShipmentTrackingNumber,
        PackageCount,
        Shipper_Name,
        Shipper_ShipperNumber,
        Shipper_Address_AddressLine1,
        Shipper_Address_AddressLine2,
        Shipper_Address_City,
        Shipper_Address_StateProvinceCode,
        Shipper_Address_PostalCode,
        Shipper_Address_CountryCode,
        ShipTo_AttentionName,
        ShipTo_PhoneNumber,
        ShipTo_Address_ConsigneeName,
        ShipTo_Address_AddressLine1,
        ShipTo_Address_City,
        ShipTo_Address_StateProvinceCode,
        ShipTo_Address_PostalCode,
        ShipTo_Address_CountryCode,
        Service_Code,
        Package_Activity_Date,
        Package_Activity_Time,
        Package_Description,
        Package_Dimensions_Length,
        Package_Dimensions_Width,
        Package_Dimensions_Height,
        Package_DimensionalWeight_UnitOfMeasurement_Code,
        Package_DimensionalWeight_Weight,
        Package_PackageWeight_Weight,
        Package_TrackingNumber,
        Package_ReferenceNumber,
        Package_PackageServiceOptions_COD,
        BillToAccount_Option,
        BillToAccount_Number,
        ShipTo_Address_AddressLine2,
        ReferenceNumber_Number,
        ReferenceNumber_Value,
        Package_ReferenceNumber_Number,
        Package_ReferenceNumber_Value,
        PackageReferenceNumber,
        ShipmentReferenceNumber,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision2,
        ActivityLocation_AddressArtifactFormat_PoliticalDivision1,
        ActivityLocation_AddressArtifactFormat_CountryCode,
        ShipperNumber,
        TrackingNumber,
        Date,
        Time
    FROM {table_name}
    ORDER BY TrackingNumber, Date
    """


def get_UPS_InvoiceDetail_data(table_name):
    return f"""
    SELECT DISTINCT
        Version,
        RecipientNumber,
        PayerAccount,
        AcctCountryOrTerritory,
        InvoiceDate,
        InvoiceNum,
        InvoiceTypeCode,
        InvoiceCurrencyCode,
        InvoiceAmt,
        TransactionDate,
        FileName
    FROM {table_name}
    ORDER BY RecipientNumber
    """


def get_UPS_InvoiceAggregated_data(table_name):
    return f"""
    SELECT DISTINCT
        RecipientNumber,
        PayerAccount,
        AcctCountryOrTerritory,
        InvoiceDate,
        InvoiceNum,
        InvoiceCurrencyCode,
        InvoiceAmt,
        TransactionDate,
        LeadShipNum,
        FileName
    FROM {table_name}
    ORDER BY RecipientNumber
    """


def get_UPS_Tracking_data(table_name):
    return f"""
    SELECT DISTINCT
        trackingNumber,
        deliveryDate,
        activity,
        packageAddress,
        packageCount,
        deliveryTime_startTime,
        deliveryTime_type,
        deliveryTime_endTime,
        currentStatus_description,
        currentStatus_code,
        service_code,
        service_levelCode,
        service_description
    FROM {table_name}
    ORDER BY trackingNumber
    """


def get_provoke_sf_assethistory_data(table_name):
    return f"""
      SELECT [AssetId]
      ,[CreatedById]
      ,[CreatedDate]
      ,[Field]
      ,[DataType]
      ,[Id]
      ,[IsDeleted]
      ,[NewValue]
      ,[OldValue]
  FROM {table_name}
  WHERE cast(CreatedDate as date) >= '2025-07-15'
AND cast(CreatedDate as date) < '2025-07-16'"""


def get_provoke_sf_auditlog_data(table_name):
    return f"""
SELECT [Asset__c]
      ,[Contact__c]
      ,[CreatedById]
      ,[CreatedDate]
      ,[Date__c]
      ,[Encrypted_New_Value__c]
      ,[Encrypted_Original_Value__c]
      ,[Field__c]
      ,[Id]
      ,[IsDeleted]
      ,--[LastModifiedById]
      --[LastModifiedDate]
       [Name]
      ,[New_Value__c]
      ,[Original_Value__c]
      ,[OwnerId]
      ,[User__c]
      ,[LastReferencedDate]
      ,[LastViewedDate]
  FROM {table_name}
WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'"""


def get_provoke_sf_casehistory_data(table_name):
    return f"""
SELECT [CaseId]
      ,[CreatedById]
      ,[CreatedDate]
      ,[DataType]
      ,[Field]
      ,[Id]
      ,[IsDeleted]
      ,[NewValue]
      ,[OldValue]
  FROM {table_name}
WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'"""


def get_provoke_sf_contacthistory_data(table_name):
    return f"""
    SELECT
        ContactId,
        CreatedById,
        CreatedDate,
        Field,
        Id,
        IsDeleted,
        NewValue,
        OldValue
    FROM {table_name}
    WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_customerdocument_data(table_name):
    return f"""
    SELECT
        Account__c,
        Case__c,
        Contact__c,
        CreatedById,
        CreatedDate,
        Document_Name__c,
        Document_Type__c,
        Id,
        IsDeleted,
        --LastModifiedById,
        --LastModifiedDate,
        Legacy_Id__c,
        Name,
        Original_File_Name__c,
        OwnerId,
        RecordTypeId,
        Created_from_lead_conversion__c,
        Document_URL__c,
        Is_Address_Validated__c,
        Is_DOB_Validated__c,
        Is_Name_Validated__c,
        Is_Phone_Validated__c,
        Is_SSN_Validated__c,
        Send_Email__c,
        Status__c,
        Acceptable_Documents__c,
        Document_Purpose__c,
        Phone_Check__c,
        Document_Uploaded_DateTime__c,
        Has_Consented__c,
        Active__c,
        Approval_DateTime__c,
        Consent_Source__c,
        POA_Address__c,
        POA_Deactivated_Date__c,
        POA_Email__c,
        POA_First_Name__c,
        POA_Last_Name__c,
        POA_Phone__c,
        Prior_Remediation_Consent_List__c,
        Remediation_Consent_Template__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_lead_data(table_name):
    return f"""
    SELECT
       Id,
        IsDeleted,
        MasterRecordId,
        LastName,
        FirstName,
        Salutation,
        MiddleName,
        Suffix,
        Name,
        RecordTypeId,
        Title,
        Company,
        Street,
        City,
        State,
        PostalCode,
        Country,
        Latitude,
        Longitude,
        GeocodeAccuracy,
        Phone,
        MobilePhone,
        Fax,
        Email,
        Website,
        PhotoUrl,
        Description,
        LeadSource,
        Status,
        Industry,
        Rating,
        AnnualRevenue,
        NumberOfEmployees,
        OwnerId,
        HasOptedOutOfEmail,
        IsConverted,
        ConvertedDate,
        ConvertedAccountId,
        ConvertedContactId,
        ConvertedOpportunityId,
        IsUnreadByOwner,
        CreatedDate,
        CreatedById,
        --LastModifiedDate,
        --LastModifiedById,
        LastActivityDate,
        DoNotCall,
        HasOptedOutOfFax,
        LastViewedDate,
        LastReferencedDate,
        LastTransferDate,
        Jigsaw,
        JigsawContactId,
        EmailBouncedReason,
        EmailBouncedDate,
        IndividualId,
        Activity_Created__c,
        Business_Phone__c,
        Campaign__c,
        Channel__c,
        Default_Text__c,
        Has_Hearing_aide__c,
        Has_Hearing_loss__c,
        Has_home_phone_line__c,
        Has_internet__c,
        Has_smart_phone__c,
        IsLead__c,
        Lead_Aging__c,
        Lead_Disposition__c,
        Non_Customer__c,
        Owner_Updated__c,
        Owner__c,
        Smart_Phone_Type__c,
        utm_campaign__c,
        utm_content__c,
        utm_medium__c,
        utm_source__c,
        utm_term__c,
        Created_From_Portal__c,
        Silanis_Fast_Track_Id__c,
        Call_Attempt_10__c,
        Call_Attempt_1__c,
        Call_Attempt_2__c,
        Call_Attempt_3__c,
        Call_Attempt_4__c,
        Call_Attempt_5__c,
        Call_Attempt_6__c,
        Call_Attempt_7__c,
        Call_Attempt_8__c,
        Call_Attempt_9__c,
        Call_Attempt_Date_10__c,
        Call_Attempt_Date_1__c,
        Call_Attempt_Date_2__c,
        Call_Attempt_Date_3__c,
        Call_Attempt_Date_4__c,
        Call_Attempt_Date_5__c,
        Call_Attempt_Date_6__c,
        Call_Attempt_Date_7__c,
        Call_Attempt_Date_8__c,
        Call_Attempt_Date_9__c,
        Call_Attempt_Type_10__c,
        Call_Attempt_Type_1__c,
        Call_Attempt_Type_2__c,
        Call_Attempt_Type_3__c,
        Call_Attempt_Type_4__c,
        Call_Attempt_Type_5__c,
        Call_Attempt_Type_6__c,
        Call_Attempt_Type_7__c,
        Call_Attempt_Type_8__c,
        Call_Attempt_Type_9__c,
        Last_Call_Attempt_Date_and_Time__c,
        Last_Call_Attempt_Number__c,
        Last_Call_Attempt_Type__c,
        pi__Needs_Score_Synced__c,
        pi__Pardot_Last_Scored_At__c,
        pi__campaign__c,
        pi__comments__c,
        pi__conversion_date__c,
        pi__conversion_object_name__c,
        pi__conversion_object_type__c,
        pi__created_date__c,
        pi__first_activity__c,
        pi__first_search_term__c,
        pi__first_search_type__c,
        pi__first_touch_url__c,
        pi__grade__c,
        pi__last_activity__c,
        pi__notes__c,
        pi__pardot_hard_bounced__c,
        pi__score__c,
        pi__url__c,
        pi__utm_campaign__c,
        pi__utm_content__c,
        pi__utm_medium__c,
        pi__utm_source__c,
        pi__utm_term__c,
        Type_of_Phone__c,
        Time_Zone__c,
        Recommended_Call_Time__c,
        RC_Transcript__c,
        IR_ActionTrackerId__c,
        IR_ClickId__c,
        IR_CustomerId__c,
        IR_EventDate__c,
        Caller_ID__c,
        IR_Update__c,
        INVOCA_FOR_SF__TextPhone__c,
        Campaign_Id_Text__c,
        IR_Oid__c,
        test_email__c,
        Sub_Channel__c,
        GACLIENTID__c,
        GAUSERID__c,
        GATRACKID__c,
        GCLID__c,
        CreatedDateTime__c,
        FacebookLeadID__c,
        ISS__c,
        OSS__c,
        Pardot_Do_Not_Email__c,
        Experiment_ID__c,
        Variation_ID__c,
        Apt_Unit_Suite__c,
        Caregiver_Email__c,
        Caregiver_First_Name__c,
        Caregiver_Last_Name__c,
        Caregiver_Primary_Phone__c,
        Caregiver_Relations__c,
        Future_service__c,
        Lead_Origin__c,
        Lead_Aging_Test__c,
        Internet_Service_Provider__c,
        Phone_Service_Provider__c,
        maps__AssignmentRule__c,
        Dialer_Failed_Reason__c,
        Dialer_Status__c,
        can_speak_and_read_English__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_orderhistory_data(table_name):
    return f"""
    SELECT
        CreatedById,
        CreatedDate,
        Field,
        Id,
        IsDeleted,
        NewValue,
        OldValue,
        OrderId
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_recordtype_data(table_name):
    return f"""
    SELECT
        BusinessProcessId,
        CreatedById,
        CreatedDate,
        Description,
        DeveloperName,
        Id,
        IsActive,
        --LastModifiedById,
        --LastModifiedDate,
        Name,
        NamespacePrefix,
        SobjectType
    FROM {table_name}
    """


def get_provoke_sf_task_data(table_name):
    return f"""
    SELECT
        AccountId,
        cast(ActivityDate as date),
        CallDisposition,
        CallDurationInSeconds,
        CallObject,
        CallType,
        CreatedById,
        CreatedDate,
        Description,
        Id,
        IsArchived,
        IsClosed,
        IsDeleted,
        IsHighPriority,
        IsRecurrence,
        IsReminderSet,
        --LastModifiedById,
        --LastModifiedDate,
        Legacy_Account_Id__c,
        Legacy_Event_ID__c,
        Legacy_Task_ID__c,
        Legacy_Task_Id_Recurring__c,
        Legacy_WhatId__c,
        Legacy_WhoId__c,
        OwnerId,
        Priority,
        rcsfl__Call_Recording__c,
        rcsfl__CALL_UNIQUE_ID__c,
        rcsfl__CALL_UUID__c,
        rcsfl__key__c,
        rcsfl__RC_Logging_Type__c,
        rcsfl__Recording_Information__c,
        RecurrenceActivityId,
        RecurrenceDayOfMonth,
        RecurrenceDayOfWeekMask,
        RecurrenceEndDateOnly,
        RecurrenceInstance,
        RecurrenceInterval,
        RecurrenceMonthOfYear,
        RecurrenceRegeneratedType,
        RecurrenceStartDateOnly,
        RecurrenceTimeZoneSidKey,
        RecurrenceType,
        ReminderDateTime,
        Status,
        Subject,
        TaskSubtype,
        Type,
        WhatCount,
        WhatId,
        WhoCount,
        WhoId,
        Call_Disposition__c,
        isPCFApprovalFax__c,
        Call_Completed_Time__c,
        Call_Confirmation_Details__c,
        Call_Start_Time__c,
        Call_Time__c,
        CompletedDateTime,
        Confirmation_Call_Completed__c,
        INVOCA_FOR_SF__Invoca_Call_Log__c,
        INVOCA_FOR_SF__Invoca_Detail__c,
        maps__BaseObjectId__c,
        maps__LayerId__c,
        maps__WA_AdvRouteWaypoint__c,
        Number_Dialed__c,
        Skill_Name__c,
        TaskWhoIds
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_workorderhistory_data(table_name):
    return f"""
    SELECT 
        CreatedById,
        CreatedDate,
        Field,
        Id,
        IsDeleted,
        NewValue,
        OldValue,
        WorkOrderId
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_account_data(table_name):
    return f"""
    SELECT
        AccountAuto__c,
        AccountNumber,
        AccountSource,
        AnnualRevenue,
        BillingCity,
        BillingCountry,
        BillingGeocodeAccuracy,
        BillingLatitude,
        BillingLongitude,
        BillingPostalCode,
        BillingState,
        BillingStreet,
        Business_Phone__c,
        Campaign__c,
        CCBridge_Version__c,
        Channel__c,
        ClearCaptions_Account_Number__c,
        Combined_usage_for_household__c,
        CompanyToken__c,
        Created_From_Portal__c,
        CreatedById,
        CreatedDate,
        Days_Since_Activity__c,
        Default_Text__c,
        Description,
        Estimated_Licenses__c,
        Fax,
        FCC_Access_Licenses__c,
        Google_Maps_Link__c,
        GP_Customer_ID__c,
        Hearing_Professional_Stage__c,
        Id,
        Industry,
        Is_Lead_Converted__c,
        IsDeleted,
        Jigsaw,
        JigsawCompanyId,
        --LastActivityDate,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        LastViewedDate,
        Legacy_Created_By__c,
        Legacy_Created_Date__c,
        Legacy_ID__c,
        Legacy_Owner_ID__c,
        Marketing_Material__c,
        Marketing_Materials__c,
        MasterRecordId,
        Name,
        NumberOfEmployees,
        OwnerId,
        Ownership,
        ParentId,
        PCF_Processing__c,
        Phone,
        PhotoUrl,
        Projected_Closing_Date__c,
        Rating,
        RecordTypeId,
        Region__c,
        Satisfaction_Indicator__c,
        Satisfaction_Level__c,
        ShippingCity,
        ShippingCountry,
        ShippingGeocodeAccuracy,
        ShippingLatitude,
        ShippingLongitude,
        ShippingPostalCode,
        ShippingState,
        ShippingStreet,
        Sic,
        SicDesc,
        Silanis_Fast_Track_Id__c,
        Site,
        Status__c,
        TickerSymbol,
        Total_Won_Opportunities__c,
        Type,
        utm_campaign__c,
        utm_content__c,
        utm_medium__c,
        utm_source__c,
        utm_term__c,
        Website,
        Account_Request_Status__c,
        Competition__c,
        Demo_Kit__c,
        HCP_Stage__c,
        HCP_Sub_Stage__c,
        maps__AssignmentRule__c,
        Office_Management_Syatem__c,
        Stage__c,
        Requested_By__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_accounthistory_data(table_name):
    return f"""
    SELECT 
        AccountId,
        CreatedById,
        CreatedDate,
        Field,
        Id,
        IsDeleted,
        NewValue,
        OldValue
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_addresses_data(table_name):
    return f"""
    SELECT
        Account__c,
        Active__c,
        Asset__c,
        City__c,
        Contact__c,
        Country__c,
        CreatedById,
        CreatedDate,
        e911__c,
        Fields_To_Update__c,
        Id,
        IsDeleted,
        IsValidated__c,
        --LastModifiedById,
        --LastModifiedDate,
        Legacy_ID__c,
        Name,
        OwnerId,
        Primary__c,
        State_Province__c,
        Street__c,
        Update_Account_Billing_Address__c,
        Update_Account_Shipping_Addres__c,
        Zip_Postal_Code__c,
        Apt_Unit_Suite__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_campaignhistory_data(table_name):
    return f"""
    SELECT 
        CampaignId,
        CreatedById,
        CreatedDate,
        Field,
        Id,
        IsDeleted,
        NewValue,
        OldValue
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-01'
    AND cast(CreatedDate as date) < '2025-08-31'
    """


def get_provoke_sf_campaignmember_data(table_name):
    return f"""
    SELECT 
        CampaignId,
        City,
        CompanyOrAccount,
        ContactId,
        Country,
        CreatedById,
        CreatedDate,
        Description,
        DoNotCall,
        Email,
        Fax,
        FirstName,
        FirstRespondedDate,
        HasOptedOutOfEmail,
        HasOptedOutOfFax,
        HasResponded,
        Id,
        IsDeleted,
        --LastModifiedById,
        --LastModifiedDate,
        LastName,
        LeadId,
        LeadOrContactId,
        LeadOrContactOwnerId,
        LeadSource,
        Legacy_Campaign_Member_ID__c,
        MobilePhone,
        Name,
        Phone,
        PostalCode,
        Salutation,
        State,
        Status,
        Street,
        Title,
        Type
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-01'
    AND cast(CreatedDate as date) < '2025-08-31'
    """


def get_provoke_sf_case_data(table_name):
    return f"""
    SELECT [AccountId]
,[Activity_Created__c]
,[AssetId]
,[Audiologist_Business__c]
,[Audiologist_City__c]
,[Audiologist_Email__c]
,[Audiologist_First_Name__c]
,[Audiologist_Last_Name__c]
,[Audiologist_Phone__c]
,[Audiologist_State__c]
,[Audiologist_Street__c]
,[Audiologist_Title__c]
,[Audiologist_Zip__c]
,[Browser__c]
,[BusinessHoursId]
,[Case_Comment_Created__c]
,[Case_Origin_Detail__c]
,[CaseNumber]
,[Category__c]
,[Category_Item__c]
,[Category_Item_Detail__c]
,[Cause__c]
,[Cause_Comments__c]
,[Cause_Sub_Category__c]
,[ClosedDate]
,[Comments]
,[Contact_Attempts__c]
,[Contact_State__c]
,[ContactEmail]
,[ContactFax]
,[ContactId]
,[ContactMobile]
,[ContactName__c]
,[ContactPhone]
,[CreatedById]
,[CreatedDate]
,[Customer_City__c]
,[Customer_Document_Id__c]
,[Customer_Email__c]
,[Customer_First_Name__c]
,[Customer_Last_Name__c]
,[Customer_Phone2__c]
,[Customer_Phone__c]
,[Customer_Source__c]
,[Customer_State__c]
,[Customer_Street__c]
,[Customer_Zip__c]
,[Description]
,[Device__c]
,[DeviceModel__c]
,[Duration_Alert__c]
,[Duration_Alert_Age_minutes__c]
,[Duration_Refresh__c]
,[Email__c]
,[Email_Attempt__c]
,[Emails_Sent__c]
,[Fax_Status__c]
,[Fax_Success__c]
,[Faxes_Sent__c]
,[Feedback__c]
,[Feedback_Comments__c]
,[Follow_up_survey_completed__c]
,[Health_Care_Professional__c]
,[Id]
,[Instructions_Attachment_Id__c]
,[IsClosed]
,[IsClosedOnCreate]
,[IsDeleted]
,[IsEscalated]
,[Labor_Source__c]
,[Last_Billable_Call__c]
,[Last_Contact__c]
,[Last_Contact_Attempt__c]
,[Last_Emailed__c]
,[Last_Error_Message__c]
,[Last_Faxed__c]
,[LastReferencedDate]
,[LastViewedDate]
,[Latest_PCF_Approval_Status__c]
,[Lead__c]
,[Lead_Source__c]
,[Legacy_Case_ID__c]
,[Legacy_Case_Number__c]
,[Legacy_Closed_Date__c]
,[Match_Type__c]
,[MRF_Attachment_Id__c]
,[MRF_ContentVersion_Id__c]
,[Next_Step_Description__c]
,[Observed_Issue_Category__c]
,[Observed_Issue_Comments__c]
,[Observed_Issue_Detail__c]
,[Observed_Issue_Sub_Category__c]
,[Opportunity__c]
,[Origin]
,[OwnerId]
,[ParentId]
,[Patient_Name__c]
,[PCF_Attachment_Id__c]
,[PCF_Signed_Attachment_Id__c]
,[Phone__c]
,[Potential_Contact__c]
,[Priority]
,[PriorityFlag__c]
,[Product__c]
,[Product_comments__c]
,[Reason]
,[Reason__c]
,[Reason_Comments__c]
,[Reason_Detail__c]
,[Reason_Detail_Date__c]
,[RecordTypeId]
,[Refund_Requested__c]
,[Related_Asset_Identifier__c]
,[Replacement_Required__c]
,[Reported_Device_Condition__c]
,[Reported_Issue_Category__c]
,[Reported_Issue_Sub_Category__c]
,[Resolution_Action__c]
,[Resolution_Action_Comments__c]
,[Resolution_Category__c]
,[Resolution_Category_Item__c]
,[Resolution_Category_Item_Detail__c]
,[Resolution_Sub_Category__c]
,[RMA_Number__c]
,[RMA_Type__c]
,[Sendnotificationemailtocontact__c]
,[Service_Request_Status__c]
,[Sfax_Incoming_Id__c]
,[Sfax_Queue_Id__c]
,[Signature_Status__c]
,[Silanis_Id__c]
,[Silanis_Signing_URL__c]
,[Silanis_Status__c]
,[SourceId]
,[SR_Completed_By__c]
,[SR_Dossier_ContactId__c]
,[SR_Id__c]
,[SR_Start_Date__c]
,[Status]
,[Status__c]
,[SubCategory__c]
,[Subject]
,[SuppliedCompany]
,[SuppliedEmail]
,[SuppliedName]
,[SuppliedPhone]
,[Terms_Of_Service__c]
,[Title__c]
,[Triage_Category__c]
,[Triage_Category_Item__c]
,[Triage_Category_Item_Detail__c]
,[Triage_Description__c]
,[Triage_Device_Condition__c]
,[Triage_Sub_Category__c]
,[Type]
,[Work_Order__c]
,[Work_Order_Id__c]
,[Case_Age_in_Days__c]
,[CCPA_Rejected_Reason__c]
,[CCPA_Request_Status__c]
,[CCPA_Response_Date__c]
,[Comment__c]
,[Date_Of_Birth__c]
,[Date_ofBirth__c]
,[Delivery_Method__c]
,[Identity_Verified__c]
,[Last_4_of_SSN__c]
,[Last_Communication_Date_Time__c]
,[Last_Communication_Via__c]
,[PCF_Approval_Fax__c]
,[Purpose_of_Request__c]
,[Reported_Issue_Comments__c]
,[Residential_Address_No_P_O_Boxes__c]
,[Total_Attempts_Calls_Emails_Faxes__c]
,[Answering_Machine__c]
,[Asset_1__c]
,[Asset_1_Last_Check_in__c]
,[Asset_1_Product_Name__c]
,[Asset_2__c]
,[Asset_2_Last_Check_in__c]
,[Asset_2_Product_Name__c]
,[Asset_3__c]
,[Asset_3_Last_Check_in__c]
,[Asset_3_Product_Name__c]
,[Asset_4__c]
,[Asset_4_Last_Check_in__c]
,[Asset_4_Product_Name__c]
,[Assist_Process__c]
,[Attempt_1__c]
,[Attempt_1_Comments__c]
,[Attempt_1_Date_Time__c]
,[Attempt_2__c]
,[Attempt_2_Comments__c]
,[Attempt_2_Date_Time__c]
,[Attempt_3__c]
,[Attempt_3_Comments__c]
,[Attempt_3_Date_Time__c]
,[Attempt_4__c]
,[Attempt_4_Comments__c]
,[Attempt_4_Date_Time__c]
,[Attempt_5__c]
,[Attempt_5_Comments__c]
,[Attempt_5_Date_Time__c]
,[Audio_confirmed__c]
,[Auto_Closed_Case__c]
,[Bulk_Updated__c]
,[BW_Order_Number__c]
,[Captioner_ID__c]
,[Case_Closed_Date__c]
,[CC_Voice_Deactivated_Date_Time__c]
,[CC_Voice_Number__c]
,[Changed_Field_List__c]
,[Confirmed_Registered_User__c]
,[Connection_Type__c]
,[Consent_Form__c]
,[Contact_Mailing_Address__c]
,[Contact_Return_DateTime__c]
,[Customer_Has_HCP__c]
,[Customer_Satisfaction__c]
,[Dialer_Failed_Reason__c]
,[Dialer_Status__c]
,[End_Point_s__c]
,[Former_CC_Voice_Number__c]
,[HCP_Type__c]
,[Is_Batch_Updated__c]
,[Is_Contact_Deactivated__c]
,[Is_Retention_Case__c]
,[Language]
,[Last_Billable_Call_Date__c]
,[MasterRecordId]
,[Medical_Release_Form__c]
,[MRF_On_File__c]
,[No_Secondary_User__c]
,[Number_of_Active_Assets__c]
,[Open_Retention_Case__c]
,[Other_Questions_Details__c]
,[Part_Number__c]
,[PCF_On_File__c]
,[Primary_Resolution_Action__c]
,[Primary_Root_Cause__c]
,[RC_Transcript__c]
,[Reason_for_Contact__c]
,[Reason_for_Contact_Detail__c]
,[Reason_for_Contact_Summary__c]
,[Related_Jira_Known_Issue__c]
,[Relation_to_the_Company__c]
,[Resolution_Detail__c]
,[Retention_Category__c]
,[Retention_Closed_Case__c]
,[Retention_Control_Group__c]
,[Retention_Reason__c]
,[Retention_Resolution__c]
,[RMA_Reason__c]
,[Root_Cause_Summary__c]
,[Secondary_Resolution_Action__c]
,[Secondary_Root_Cause__c]
,[Submitted_City__c]
,[Submitted_State__c]
,[Submitted_Street__c]
,[Submitted_Zip_Code__c]
,[SW_Version__c]
,[Technician__c]
,[Tertiary_Resolution_Action__c]
,[Tertiary_Root_Cause__c]
,[Test_Retention_Control_Group__c]
,[Known_SW_or_Hardware_Issue__c]
,[Dialer_Attempts__c]
,[Is_Certified_in_30_Days__c]
,[End_Point__c]
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-07-28'
    AND cast(CreatedDate as date) < '2025-07-29'
    """


def get_provoke_sf_ccwsasset_data(table_name):
    return f"""
    SELECT
        active__c,
        code__c,
        configVersion__c,
        countryCode__c,
        CreatedById,
        CreatedDate,
        createdOn__c,
        deviceID__c,
        deviceState__c,
        deviceType__c,
        firmwareVersion__c,
        generated__c,
        Id,
        IsDeleted,
        LastActivityDate,
        --lastCheckIn__c,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        --lastUpdated__c,
        LastViewedDate,
        Name,
        number__c,
        OwnerId,
        partnerCode__c,
        POMStatus__c,
        PSTNState__c,
        pushToken__c,
        SIPLocalState__c,
        SIPRemoteState__c,
        type__c,
        Original_DeviceType__c,
        Service_Limitation_IP_Address__c
        --Service_Limitation_TimeStamp__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_ccwsassethistory_data(table_name):
    return f"""
    SELECT 
        active__c,
        Asset__c,
        CreatedById,
        CreatedDate,
        createdOn__c,
        deviceID__c,
        generated__c,
        Id,
        IsDeleted,
        LastActivityDate,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        lastUpdated__c,
        lastUpdated_deviceID_userID__c,
        LastViewedDate,
        Name,
        OwnerId,
        type__c,
        userID__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_chatteractivity_data(table_name):
    return f"""
    SELECT
        CommentCount,
        CommentReceivedCount,
        Id,
        InfluenceRawRank,
        LikeReceivedCount,
        ParentId,
        PostCount
    FROM {table_name}
    """


def get_provoke_sf_chatterextension_data(table_name):
    return f"""
    SELECT 
        CompositionComponentEnumOrId,
        CreatedById,
        CreatedDate,
        Description,
        DeveloperName,
        ExtensionName,
        HeaderText,
        HoverText,
        IconId,
        Id,
        IsDeleted,
        IsProtected,
        Language,
        --LastModifiedById,
        --LastModifiedDate,
        MasterLabel,
        NamespacePrefix,
        RenderComponentEnumOrId,
        Type
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_chatterextensionconfig_data(table_name):
    return f"""
    SELECT 
        CanCreate,
        CanRead,
        ChatterExtensionId,
        CreatedById,
        CreatedDate,
        Id,
        IsDeleted,
        --LastModifiedById,
        --LastModifiedDate,
        Position
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_dialer_data(table_name):
    return f"""
    SELECT 
        Id,
        OwnerId,
        IsDeleted,
        Name,
        CreatedDate,
        CreatedById,
        --LastModifiedDate,
        --LastModifiedById,
        Call_Attempts__c,
        Calling_Days__c,
        Dialer_Status_Description__c,
        Disposition__c,
        Lead__c,
        Status__c,
        Work_Order__c,
        Is_Work_Order_Contact_CreatedDate_Valid__c,
        Suppression_Formula__c,
        Work_Order_Contact_DNC__c,
        Work_Order_Contact__c,
        Work_Order_Customer_Phone__c,
        Work_Order_Customer_PostalCode__c,
        Work_Order_Labor_Source__c,
        Work_Order_ParentID__c,
        Work_Order_Primary_Number__c,
        Work_Order_Secondary_Number__c,
        Work_Order_Start_Date__c,
        Work_Order_Start_Time_Window__c,
        Work_Order_Status__c,
        Work_Order_Tertiary_Number__c,
        Work_Order_Product__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-01'
    AND cast(CreatedDate as date) < '2025-08-31'
    """


def get_provoke_sf_evaluation_data(table_name):
    return f"""
    SELECT 
        Accent_Notes__c,
        Accent_s_Impacted_Captioning__c,
        Accuracy__c,
        AccuracyExcludingDragonErrors__c,
        Agent__c,
        AgentNumber__c,
        ApproximateDragonErrors__c,
        AudioIssues__c,
        Background_Conversation__c,
        Call_Stop_Time__c,
        Call_Type_Notes__c,
        Call_Types_SAM__c,
        CallbackNumber__c,
        CalledNumber__c,
        CallStartTime__c,
        CallType__c,
        Connect_to_Agent_Time__c,
        Correct_Category_Selected__c,
        CreatedById,
        CreatedDate,
        Customer_view_Experience__c,
        Dashvue_Accuracy__c,
        Device__c,
        Different_Language__c,
        Evaluation_Status__c,
        EvaluationScript__c,
        Half_point_words__c,
        Hang_Ups__c,
        Impact_to_Customer__c,
        Impact_to_Customer_Notes__c,
        IsDeleted,
        LastActivityDate,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        LastViewedDate,
        Legacy_ID__c,
        Macros_Voice_Shortcuts__c,
        Monitor_End_Time__c,
        Monitor_Start_Time__c,
        MonitorSessionID__c,
        Name,
        Notes__c,
        Other_Observations__c,
        OwnerId,
        Pace_of_Call__c,
        Pace_of_Call_Notes__c,
        PR_Filed__c,
        Problem_reporting_notes__c,
        Procedure_Notes__c,
        Provider__c,
        RecordTypeId,
        Remote_Errors__c,
        Remote_Evaluator__c,
        Remote_Script_Number__c,
        Remote_Total_Errors__c,
        ScriptTotalWords__c,
        Silence_Mid_Call__c,
        Id,
        SOS__c,
        Text_Clumping_Notes__c,
        TextClumping__c,
        Total_Words_Displayed__c,
        TotalVerbatim__c,
        TotalWords__c,
        Transfers__c,
        VoiceWordsAdded__c,
        WordsAdded__c,
        WordsChanged__c,
        WordsOmitted__c
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-07-10'
    AND cast(CreatedDate as date) < '2025-07-14'
    """


def get_billing_calldetails_data_dispositions(start_date, end_date, disposition_name):
    return f"""
SELECT
	  [SessionID]
	  ,[ConvoID]	
      ,[HandoffDateTime]
      ,[HandoffDateTimeRounded]
      ,[SessionStartTime]
      ,[SessionStartTimeRounded]
      ,[SessionEndTime]
      ,[SessionEndTimeRounded]
      ,[RowSessionStartTime]
      ,[RowSessionStartTimeRounded]
      ,[RowSessionEndTime]
      ,[RowSessionEndTimeRounded]
      ,[ConvoStartTime]
      ,[ConvoStartTimeRounded]
      ,[ConvoEndTime]
      ,[ConvoEndTimeRounded]
      ,[AcceptDateTime]
      ,[AcceptDateTimeRounded]
      ,[AnswerDateTime]
      ,[AnswerDateTimeRounded]
      ,CASE WHEN [SourceRowSessionStartTime] = '9999-12-31' THEN NULL ELSE [SourceRowSessionStartTime] END AS [SourceRowSessionStartTime]
      ,CASE WHEN [SourceRowSessionEndTime] = '9999-12-31' THEN NULL ELSE [SourceRowSessionEndTime] END AS [SourceRowSessionEndTime]
      ,[DisconnectTime]
 FROM [BI_OLAP].[dbo].[vw_F_CallData_Details]  C
       join BI_OLAP.[dbo].[Dim_Disposition] D
        on C.[DispositionID]=D.[DispositionID]
       WHERE cast( C.HandoffDateTime as date) >='{start_date}'  
       AND cast( C.HandoffDateTime as date) <= '{end_date}'
       AND D.[DispositionETL]='{disposition_name}'
order by SessionID,ConvoID
"""


def get_billing_cleanse_disposition_data(start_date, end_date, disposition_name):
    return f"""
    SELECT  
	  C.[sessionID] as [SessionID]
	  ,C.[legacyConvoID] as [ConvoID]	
      ,C.[handoffTime_PST] as [HandoffDateTime]
	  ,[handoffTimeRounded_PST] as [HandoffDateTimeRounded]
      ,[sessionStartTime_PST] as [SessionStartTime]
	  ,[sessionStartTimeRounded_PST] as [SessionStartTimeRounded]
      ,[sessionEndTime_PST] as [SessionEndTime]
	  ,[sessionEndTimeRounded_PST] as [SessionEndTimeRounded]
      ,[rowSessionStartTime_PST] as [RowSessionStartTime]
	  ,[rowSessionStartTimeRounded_PST] as [RowSessionStartTimeRounded]
      ,[rowSessionEndTime_PST] as [RowSessionEndTime]
	  ,[rowSessionEndTimeRounded_PST] as [RowSessionEndTimeRounded]		
      ,[convoStartTime_PST] as [ConvoStartTime]
	  ,[convoStartTimeRounded_PST] as [ConvoStartTimeRounded]
      ,[convoEndTime_PST] as [ConvoEndTime]
	  ,[convoEndTimeRounded_PST] as [ConvoEndTimeRounded]			
	  ,[acceptTime_PST] as [AcceptDateTime]
	  ,[acceptTimeRounded_PST] as [AcceptDateTimeRounded]
      ,[answeredTime_PST] as [AnswerDateTime]
	  ,[answeredTimeRounded_PST] as [AnswerDateTimeRounded]
      ,[sourceRowSessionStartTime_PST] as [SourceRowSessionStartTime]
      ,[sourceRowSessionEndTime_PST] as [SourceRowSessionEndTime]
      ,[disconnectTime_PST] as [DisconnectTime]
 FROM Silver.billing.cdr_cleanse C
    JOIN Silver.billing.cdr_disposition D
        ON C.sessionID = D.sessionID AND C.convoID = D.convoID
    WHERE cast(C.handoffTime_PST as date) >='{start_date}' 
        AND cast(C.handoffTime_PST as date) <= '{end_date}'
    AND D.dispositionTypeCode = '{disposition_name}'
order by SessionID,[ConvoID]
"""


def get_billing_calldetails_data_seconds_minutes(start_date, end_date, disposition_name):
    return f"""
    SELECT 
       cast([HandoffDateTime] as Date) [HandoffDateTime]
      ,Sum([ConvoMinutesBillableRounded]) [sumofConvoMinutesBillableRounded]
      ,Sum([ConvoSecondsRounded]) [sumofConvoSecondsRounded]
      ,Sum([ConvoMinutesRounded]) [sumofConvoMinutesRounded]
      ,Sum([SessionSecondsRounded]) [sumofSessionSecondsRounded]
      ,Sum([SessionMinutesRounded]) [sumofSessionMinutesRounded]
      ,Sum([AnsweredSeconds]) [sumofAnsweredSeconds]
      ,Sum([AbandonSeconds]) [sumofAbandonSeconds]
 FROM [BI_OLAP].[dbo].[vw_F_CallData_Details]  C
       join BI_OLAP.[dbo].[Dim_Disposition] D
        on C.[DispositionID]=D.[DispositionID]
       WHERE cast( C.HandoffDateTime as date) >='{start_date}'  
       AND cast( C.HandoffDateTime as date) <= '{end_date}'
       AND D.[DispositionETL]='{disposition_name}'
Group by  cast( C.HandoffDateTime as date)
Order by cast( C.HandoffDateTime as date);
"""


def get_billing_cleanse_disposition_seconds_minutes(start_date, end_date, disposition_name):
    return f"""
SELECT 
        cast(C.handoffTime_PST as date) HandoffDateTime,
        sum(D.convoMinutesBillableRounded) sumofConvoMinutesBillableRounded,
        sum(D.convoSecondsRounded) sumofConvoSecondsRounded,
        sum(D.convoMinutesRounded) sumofConvoMinutesRounded,
        sum(D.sessionSecondsRounded) sumofSessionSecondsRounded,
        sum(D.sessionMinutesRounded) sumofSessionMinutesRounded,
        sum(D.[answeredSeconds]) sumofAnsweredSeconds,
        sum(D.[abandonSeconds]) sumofAbandonSeconds
 FROM Silver.billing.cdr_cleanse C
    JOIN Silver.billing.cdr_disposition D
        ON C.sessionID = D.sessionID AND C.convoID = D.convoID
    WHERE cast( C.handoffTime_PST as date) >='{start_date}' 
        AND cast( C.handoffTime_PST as date) <= '{end_date}'
    AND D.dispositionTypeCode = '{disposition_name}'
group by  cast( C.handoffTime_PST as date)
order by cast( C.handoffTime_PST as date);"""


def get_provoke_sf_event_data(table_name):
    return f"""
    SELECT 
        AccountId,
        ActivityDate,
        ActivityDateTime,
        CreatedById,
        CreatedDate,
        Description,
        DurationInMinutes,
        EndDateTime,
        EventSubtype,
        GroupEventType,
        Id,
        IsAllDayEvent,
        IsArchived,
        IsChild,
        IsDeleted,
        IsGroupEvent,
        IsPrivate,
        IsRecurrence,
        IsRecurrence2,
        IsRecurrence2Exception,
        IsRecurrence2Exclusion,
        IsReminderSet,
        --LastModifiedById,
        --LastModifiedDate,
        Legacy_Account_Id__c,
        Legacy_Event_ID__c,
        Legacy_Task_ID__c,
        Legacy_Task_Id_Recurring__c,
        Legacy_WhatId__c,
        Legacy_WhoId__c,
        Location,
        OwnerId,
        rcsfl__Call_Recording__c,
        rcsfl__CALL_UNIQUE_ID__c,
        rcsfl__CALL_UUID__c,
        rcsfl__key__c,
        rcsfl__RC_Logging_Type__c,
        rcsfl__Recording_Information__c,
        Recurrence2PatternStartDate,
        Recurrence2PatternText,
        Recurrence2PatternTimeZone,
        Recurrence2PatternVersion,
        RecurrenceActivityId,
        RecurrenceDayOfMonth,
        RecurrenceDayOfWeekMask,
        RecurrenceEndDateOnly,
        RecurrenceInstance,
        RecurrenceInterval,
        RecurrenceMonthOfYear,
        RecurrenceStartDateTime,
        RecurrenceTimeZoneSidKey,
        RecurrenceType,
        ReminderDateTime,
        ShowAs,
        StartDateTime,
        Subject,
        Type,
        WhatCount,
        WhatId,
        WhoCount,
        WhoId,
        isPCFApprovalFax__c,
        Call_Disposition__c,
        Call_Completed_Time__c,
        Call_Confirmation_Details__c,
        Call_Start_Time__c,
        Call_Time__c,
        Confirmation_Call_Completed__c,
        EndDate,
        INVOCA_FOR_SF__Invoca_Call_Log__c,
        INVOCA_FOR_SF__Invoca_Detail__c,
        maps__BaseObjectId__c,
        maps__LayerId__c,
        maps__WA_AdvRouteWaypoint__c,
        Number_Dialed__c,
        Skill_Name__c,
        UndecidedEventInviteeIds,
        AcceptedEventInviteeIds,
        DeclinedEventInviteeIds,
        EventWhoIds
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2024-06-17'
    AND cast(CreatedDate as date) < '2024-06-23'
    """


def get_provoke_sf_leadhistory_data(table_name):
    return f"""
    SELECT
        CreatedById,
        CreatedDate,
        DataType,
        Field,
        Id,
        IsDeleted,
        LeadId,
        NewValue,
        OldValue
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_note_data(table_name):
    return f"""
    SELECT
        Body,
        CreatedById,
        CreatedDate,
        Id,
        IsDeleted,
        IsPrivate,
        --LastModifiedById,
        --LastModifiedDate,
        OwnerId,
        ParentId,
        Title
    FROM {table_name}
    """


def get_provoke_sf_opportunity_data(table_name):
    return f"""
    SELECT 
        AccountId,
        Amount,
        Budget_Confirmed__c,
        CampaignId,
        Case__c,
        CloseDate,
        Contact__c,
        ContractId,
        CreatedById,
        CreatedDate,
        CUCM_Version__c,
        Deployment_Completed_Date__c,
        Deployment_Start_Date__c,
        Deployment_Status__c,
        Description,
        Discovery_Completed__c,
        Equipment_Used__c,
        Estimated_Expanded_Monthly_Minutes__c,
        Estimated_Expansion_Users__c,
        Estimated_Initial_Monthly_Minutes__c,
        Executed_TOU_Date__c,
        Expansion_status__c,
        ExpectedRevenue,
        Feedback__c,
        Feedback_Comments__c,
        Fiscal,
        FiscalQuarter,
        FiscalYear,
        ForecastCategory,
        ForecastCategoryName,
        HasOpenActivity,
        HasOpportunityLineItem,
        HasOverdueTask,
        Id,
        Initial_Expansion_End_Date__c,
        Initial_Expansion_Start_Date__c,
        Inside_Sales_Rep__c,
        Installation_Date__c,
        IsClosed,
        IsDeleted,
        IsPrivate,
        IsWon,
        LastActivityDate,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        LastViewedDate,
        LeadSource,
        Legacy_ID__c,
        Loss_Reason__c,
        Name,
        NextStep,
        Number_of_Initial_Users__c,
        OwnerId,
        Pricebook2Id,
        Probability,
        Reason__c,
        Reason_Comments__c,
        Reason_Detail__c,
        Reason_Detail_Date__c,
        RecordTypeId,
        ROI_Analysis_Completed__c,
        Service_Request_Status__c,
        SR_Completed_By__c,
        SR_Completed_Date__c,
        SR_Dossier_ContactId__c,
        SR_Id__c,
        SR_Start_Date__c,
        Stage_Start_Date__c,
        StageName,
        SyncedQuoteId,
        Terms_of_Service__c,
        TotalOpportunityQuantity,
        Type,
        User_training_date__c,
        utm_campaign__c,
        utm_content__c,
        utm_medium__c,
        utm_source__c,
        utm_term__c,
        Winning_Competitor__c,
        Work_Order__c,
        ContactId,
        GACLIENTID__c,
        GATRACKID__c,
        GAUSERID__c,
        GCLID__c,
        INVOCA_FOR_SF__TrackingNumber__c,
        LastStageChangeDate,
        PushCount
    FROM {table_name}
    """


def get_provoke_sf_opportunitycontactrole_data(table_name):
    return f"""
    SELECT
        ContactId,
        CreatedById,
        CreatedDate,
        Id,
        IsDeleted,
        IsPrimary,
        --LastModifiedById,
        --LastModifiedDate,
        OpportunityId,
        Role
    FROM {table_name}
    """


def get_provoke_sf_orderitemhistory_data(table_name):
    return f"""
    SELECT 
        CreatedById,
        CreatedDate,
        Field,
        Id,
        IsDeleted,
        NewValue,
        OldValue,
        OrderItemId
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2025-08-02'
    AND cast(CreatedDate as date) < '2025-08-03'
    """


def get_provoke_sf_surveyresponse_data(table_name):
    return f"""
    SELECT 
        Campaign__c,
        Case__c,
        Contact__c,
        CreatedById,
        CreatedDate,
        Id,
        IsDeleted,
        LastActivityDate,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        LastViewedDate,
        Name,
        OwnerId,
        Question_10__c,
        Question_1__c,
        Question_2__c,
        Question_3__c,
        Question_4__c,
        Question_5__c,
        Question_6__c,
        Question_7__c,
        Question_8__c,
        Question_9__c,
        RecordTypeId,
        Response_10__c,
        Response_1__c,
        Response_2__c,
        Response_3__c,
        Response_4__c,
        Response_5__c,
        Response_6__c,
        Response_7__c,
        Response_8__c,
        Response_9__c,
        Survey_Number__c,
        Survey_Response_Name__c,
        Work_Order__c,
        Consent_Form_Answer__c,
        Consent_Form_Question__c,
        Response_Received_Date__c,
        Survey_Start_Time__c,
        Labor_Source__c,
        Technician__c
    FROM {table_name}
    """


def get_provoke_sf_user_data(table_name):
    return f"""
    SELECT 
        AboutMe,
        AccountId,
        Alias,
        BadgeText,
        BannerPhotoUrl,
        CallCenterId,
        City,
        CommunityNickname,
        CompanyName,
        ContactId,
        Country,
        CreatedById,
        CreatedDate,
        Deactivated_Date__c,
        DefaultGroupNotificationFrequency,
        DelegatedApproverId,
        Department,
        DigestFrequency,
        Division,
        Email,
        EmailEncodingKey,
        EmailPreferencesAutoBcc,
        EmailPreferencesAutoBccStayInTouch,
        EmailPreferencesStayInTouchReminder,
        EmployeeNumber,
        ERP_ID__c,
        Extension,
        Fax,
        FederationIdentifier,
        FirstName,
        ForecastEnabled,
        FullPhotoUrl,
        GeocodeAccuracy,
        Id,
        IndividualId,
        IsActive,
        IsExtIndicatorVisible,
        IsProfilePhotoActive,
        LanguageLocaleKey,
        Last_True_Up_Date__c,
        LastLoginDate,
        --LastModifiedById,
        --LastModifiedDate,
        LastName,
        LastReferencedDate,
        LastViewedDate,
        Latitude,
        Legacy_ID__c,
        Legacy_Last_Login__c,
        Legacy_Last_Password_Change__c,
        legacyCreatedbyID__c,
        Legacycreateddate__c,
        LocaleSidKey,
        Location_ID__c,
        Longitude,
        ManagerId,
        MediumBannerPhotoUrl,
        MediumPhotoUrl,
        MiddleName,
        MobilePhone,
        Name,
        OfflinePdaTrialExpirationDate,
        OfflineTrialExpirationDate,
        OutOfOfficeMessage,
        Phone,
        PostalCode,
        ProfileId,
        ReceivesAdminInfoEmails,
        ReceivesInfoEmails,
        Region__c,
        SenderEmail,
        SenderName,
        Signature,
        SmallBannerPhotoUrl,
        SmallPhotoUrl,
        State,
        StayInTouchNote,
        StayInTouchSignature,
        StayInTouchSubject,
        Street,
        Suffix,
        TimeZoneSidKey,
        Title,
        Username,
        UserPermissionsAvantgoUser,
        UserPermissionsCallCenterAutoLogin,
        UserPermissionsInteractionUser,
        UserPermissionsKnowledgeUser,
        UserPermissionsMarketingUser,
        UserPermissionsMobileUser,
        UserPermissionsOfflineUser,
        UserPermissionsSFContentUser,
        UserPermissionsSupportUser,
        UserPreferencesActivityRemindersPopup,
        UserPreferencesApexPagesDeveloperMode,
        UserPreferencesCacheDiagnostics,
        UserPreferencesCreateLEXAppsWTShown,
        UserPreferencesDisableAllFeedsEmail,
        UserPreferencesDisableBookmarkEmail,
        UserPreferencesDisableChangeCommentEmail,
        UserPreferencesDisableEndorsementEmail,
        UserPreferencesDisableFileShareNotificationsForApi,
        UserPreferencesDisableFollowersEmail,
        UserPreferencesDisableLaterCommentEmail,
        UserPreferencesDisableLikeEmail,
        UserPreferencesDisableMentionsPostEmail,
        UserPreferencesDisableMessageEmail,
        UserPreferencesDisableProfilePostEmail,
        UserPreferencesDisableSharePostEmail,
        UserPreferencesDisCommentAfterLikeEmail,
        UserPreferencesDisMentionsCommentEmail,
        UserPreferencesDisProfPostCommentEmail,
        UserPreferencesEnableAutoSubForFeeds,
        UserPreferencesEventRemindersCheckboxDefault,
        UserPreferencesExcludeMailAppAttachments,
        UserPreferencesFavoritesShowTopFavorites,
        UserPreferencesFavoritesWTShown,
        UserPreferencesGlobalNavBarWTShown,
        UserPreferencesGlobalNavGridMenuWTShown,
        UserPreferencesHasCelebrationBadge,
        UserPreferencesHideBiggerPhotoCallout,
        UserPreferencesHideChatterOnboardingSplash,
        UserPreferencesHideCSNDesktopTask,
        UserPreferencesHideCSNGetChatterMobileTask,
        UserPreferencesHideEndUserOnboardingAssistantModal,
        UserPreferencesHideLightningMigrationModal,
        UserPreferencesHideS1BrowserUI,
        UserPreferencesHideSecondChatterOnboardingSplash,
        UserPreferencesHideSfxWelcomeMat,
        UserPreferencesLightningExperiencePreferred,
        UserPreferencesNewLightningReportRunPageEnabled,
        UserPreferencesPathAssistantCollapsed,
        UserPreferencesPipelineViewHideHelpPopover,
        UserPreferencesPreviewCustomTheme,
        UserPreferencesRecordHomeReservedWTShown,
        UserPreferencesRecordHomeSectionCollapseWTShown,
        UserPreferencesReminderSoundOff,
        UserPreferencesShowCityToExternalUsers,
        UserPreferencesShowCityToGuestUsers,
        UserPreferencesShowCountryToExternalUsers,
        UserPreferencesShowCountryToGuestUsers,
        UserPreferencesShowEmailToExternalUsers,
        UserPreferencesShowEmailToGuestUsers,
        UserPreferencesShowFaxToExternalUsers,
        UserPreferencesShowFaxToGuestUsers,
        UserPreferencesShowManagerToExternalUsers,
        UserPreferencesShowManagerToGuestUsers,
        UserPreferencesShowMobilePhoneToExternalUsers,
        UserPreferencesShowMobilePhoneToGuestUsers,
        UserPreferencesShowPostalCodeToExternalUsers,
        UserPreferencesShowPostalCodeToGuestUsers,
        UserPreferencesShowProfilePicToGuestUsers,
        UserPreferencesShowStateToExternalUsers,
        UserPreferencesShowStateToGuestUsers,
        UserPreferencesShowStreetAddressToExternalUsers,
        UserPreferencesShowStreetAddressToGuestUsers,
        UserPreferencesShowTitleToExternalUsers,
        UserPreferencesShowTitleToGuestUsers,
        UserPreferencesShowWorkPhoneToExternalUsers,
        UserPreferencesShowWorkPhoneToGuestUsers,
        UserPreferencesSortFeedByComment,
        UserPreferencesSuppressEventSFXReminders,
        UserPreferencesSuppressTaskSFXReminders,
        UserPreferencesTaskRemindersCheckboxDefault,
        UserPreferencesUserDebugModePref,
        UserRoleId,
        UserType,
        Description__c,
        Manager__c,
        maps__AllowMapsExports__c,
        maps__BetaTester__c,
        maps__DefaultLatitude__c,
        maps__DefaultLongitude__c,
        maps__DefaultProximityRadius__c,
        maps__DefaultType__c,
        maps__DefaultZoomLevel__c,
        maps__DeviceId__c,
        maps__DeviceVendor__c,
        maps__EditMapsOrgWideQueries__c,
        maps__FinishedAdvRouteSetup__c,
        maps__MapsSetting__c,
        maps__MaxExportSize__c,
        maps__MaxQuerySize__c,
        maps__PreferredTypeOfMeasurement__c,
        maps__ReceiveBatchExceptionEmails__c,
        maps__TestUserLookup__c,
        maps__TPApprover__c,
        maps__TPPublisher__c,
        maps__Version__c,
        pi__Can_View_Not_Assigned_Prospects__c,
        pi__Pardot_Api_Key__c,
        pi__Pardot_Api_Version__c,
        pi__Pardot_User_Id__c,
        pi__Pardot_User_Key__c,
        pi__Pardot_User_Role__c,
        site__c,
        UserPreferencesHideBrowseProductRedirectConfirmation,
        UserPreferencesHideOnlineSalesAppWelcomeMat,
        UserPreferencesReverseOpenActivitiesView,
        UserPreferencesSRHOverrideActivities,
        UserPreferencesHideStatementsRedirectConfirmation,
        UserPreferencesNativeEmailClient,
        UserPreferencesSendListEmailThroughExternalService,
        Locale_Code__c,
        UserPreferencesHasSentWarningEmail,
        UserPreferencesHasSentWarningEmail238,
        UserPreferencesHasSentWarningEmail240,
        UserPreferencesReceiveNoNotificationsAsApprover,
        UserPreferencesReceiveNotificationsAsDelegatedApprover,
        UserPreferencesShowForecastingChangeSignals
    FROM {table_name}
    """


def get_provoke_sf_workorderlineitem_data(table_name):
    return f"""
    SELECT 
        AssetId,
        City,
        Country,
        CreatedById,
        CreatedDate,
        Description,
        Discount,
        Duration,
        DurationInMinutes,
        DurationType,
        EndDate,
        GeocodeAccuracy,
        Id,
        IsClosed,
        IsDeleted,
        --LastModifiedById,
        --LastModifiedDate,
        LastReferencedDate,
        LastViewedDate,
        Latitude,
        LineItemNumber,
        ListPrice,
        Longitude,
        OrderId,
        ParentWorkOrderLineItemId,
        PostalCode,
        PricebookEntryId,
        Priority,
        Product2Id,
        Quantity,
        RootWorkOrderLineItemId,
        ServiceAppointmentCount,
        StartDate,
        State,
        Status,
        StatusCategory,
        Street,
        Subject,
        Subtotal,
        TotalPrice,
        UnitPrice,
        WorkOrderId,
        LocationId
    FROM {table_name}
    """


def get_provoke_sf_workorder_data(table_name):
    return f"""
    SELECT 
        AccountId,
        Age__c,
        AssetId,
        BusinessHoursId,
        Cancellation_Reason__c,
        CaseId,
        City,
        Completed_By__c,
        Completed_Date__c,
        ContactId,
        Country,
        Created_From_Portal__c,
        CreatedById,
        CreatedDate,
        Customer_AccountID__c,
        Customer_Email__c,
        Customer_Password__c,
        Customer_Phone__c,
        Customer_Type__c,
        Customer_User_Name__c,
        Description,
        Device_Activated_Date__c,
        Device_Paired_Date__c,
        Device_Serial_Number_ESN__c,
        Device_Type__c,
        Discount,
        Documents_Needed__c,
        Duration,
        DurationInMinutes,
        DurationType,
        End_Time_Local__c,
        EndDate,
        GeocodeAccuracy,
        Geolocation__Latitude__s,
        Geolocation__Longitude__s,
        GrandTotal,
        Id,
        IsClosed,
        IsDeleted,
        Labor_Source__c,
        Last_Closed_Cancelled_By__c,
        Last_Closed_Cancelled_date__c,
        Last_Closed_Cancelled_date_Backend__c,
        LastReferencedDate,
        LastViewedDate,
        Latitude,
        Legacy_Device_ID__c,
        Legacy_Service_Request_ID__c,
        LineItemCount,
        Longitude,
        Opportunity__c,
        Order__c,
        OwnerId,
        ParentWorkOrderId,
        Password__c,
        PostalCode,
        Pricebook2Id,
        Priority,
        RecordTypeId,
        Referal_Bonus__c,
        Reference_Number__c,
        Referral_Technician__c,
        Referral_Technician_Name__c,
        Region__c,
        RootWorkOrderId,
        Service_Notes__c,
        Service_Request_Status__c,
        Service_Request_Type__c,
        ServiceAppointmentCount,
        Start_Date__c,
        Start_Time_Local__c,
        Start_Time_Window__c,
        StartDate,
        State,
        Status,
        StatusCategory,
        Street,
        Subject,
        Subtotal,
        Tax,
        Technician__c,
        Technician_Code__c,
        Technician_Name__c,
        TotalPrice,
        utm_campaign__c,
        utm_content__c,
        utm_medium__c,
        utm_source__c,
        utm_term__c,
        WorkOrderNumber,
        FN_Condition__c,
        FN_Confirmed__c,
        FN_Expenses__c,
        FN_First_Check_In__c,
        FN_First_Check_In_Date__c,
        FN_First_Check_in_Time__c,
        FN_First_Check_Out__c,
        FN_First_Check_out_Time__c,
        FN_Is_Routed__c,
        FN_Location_Type__c,
        FN_NCNS__c,
        FN_Provider_Email__c,
        FN_Provider_First_Name__c,
        FN_Provider_Last_Name__c,
        FN_Provider_Mobile__c,
        FN_Status__c,
        FN_Sub_Status__c,
        FN_Template__c,
        FN_Total_Hours__c,
        FN_WorkOrder_ID__c,
        Customer_Full_Name__c,
        Work_Order_Manager__c,
        Apt_Unit_Suit__c,
        Asset_Connection_Type__c,
        Barrister_Response__c,
        Call_Confirmation_Details__c,
        Campaign_Type__c,
        Cancellation_Comments__c,
        ClearCaptions_Phone__c,
        Confirmation_Call_Completed__c,
        Connection_Type__c,
        Contact_Campaign__c,
        Customer_PostalCode__c,
        Customer_State__c,
        Customer_Street__c,
        Declined__c,
        Document_Remediation__c,
        FN_Deliverable_Tags__c,
        FN_Install_Date__c,
        FN_Install_Time__c,
        FN_text_Time__c,
        Fulfillment__c,
        ID_number__c,
        Install_Decision__c,
        Install_Decision_By__c,
        Install_Decision_Time__c,
        Is_Local_Campaign__c,
        Is_Password_Changed__c,
        IsPairedDate__c,
        ISS__c,
        Item_Price__c,
        LeadSource__c,
        LocationId,
        LocationName__c,
        Logged_In__c,
        Logged_Out__c,
        Missed_Installation_WO_History__c,
        Notes__c,
        On_Hold_Reason__c,
        On_Hold_Visit_Status__c,
        OSS__c,
        PocEmail__c,
        PocPhone__c,
        ProblemDescription__c,
        ProductName__c,
        Provider_Name__c,
        Self_Installation__c,
        SerialNo__c,
        ServiceOrderID__c,
        Special_Delivery_Instructions__c,
        Special_Instructions__c,
        State_WorkOrder__c,
        System_Updated__c,
        Contract_ID__c,
        Customer_City__c,
        Reschedule_Reason__c,
        Approved_Recon__c,
        Recon_Comments__c,
        Recon_Status__c,
        WO_Closed_Canceled_By__c,
        Incomplete_Reason__c,
        Incomplete_Sub_Reason__c,
        Incomplete_Visit_Status__c,
        Reschedule_Visit_Status__c,
        Parent_Work_Order_Number__c,
        Parent_Case_Number__c,
        Incomplete_Comments__c,
        Self_Install_Reason__c,
        Self_Install_Sub_Reason__c,
        Provider_ID__c,
        TableID
    FROM {table_name} WHERE cast(CreatedDate as date) >= '2023-01-01'
    AND cast(CreatedDate as date) < '2023-01-03'
    """


def get_provoke_sf_contact_data(table_name):
    return f"""
    SELECT 
        AccountId,
        Active__c,
        Address_Geocode_Accuracy__c,
        Address_Latitude__c,
        Address_Longitude__c,
        Address_Validated__c,
        AddressValidated__c,
        Alternative_Contact__c,
        Alternative_Contact_Phone__c,
        Alternative_Contact_Relationship__c,
        Apt_Unit_Suite__c,
        Asset__c,
        AssistantName,
        AssistantPhone,
        Audiologist_PCF_E_mail_Content__c,
        Billable_Mins_Prior01Month__c,
        Birthdate,
        Business_or_Facility_information__c,
        Business_Phone__c,
        Campaign__c,
        Campaign_ID__c,
        can_speak_and_read_English__c,
        Caregiver__c,
        Caregiver_Email__c,
        Caregiver_Last_Name__c,
        Caregiver_Primary_Phone__c,
        Caregiver_Relations__c,
        CB_active__c,
        CB_Certified_On__c,
        CB_userID__c,
        CC_Voice_Number__c,
        CCWS_User_Create_Response__c,
        CCWS_User_Deactivate_Response__c,
        Certified__c,
        Certified_On__c,
        CH_Report_Check__c,
        Changed_Field_List__c,
        Channel__c,
        ClearCaptions_Account_Number__c,
        Competitor_phone_in_home__c,
        Completed_Welcome_Call__c,
        Concierge_Escalated__c,
        Concierge_Escalated_Reason__c,
        Concierge_User__c,
        ConciergeUserisCurrentUser__c,
        Connect_to_Device_by__c,
        Consent_Form__c,
        Consent_Form_on_file__c,
        Consent_Sent__c,
        Consent_Sent_To__c,
        Consent_Source__c,
        Consent_URL__c,
        Contact_Automation_URL__c,
        Contact_Full_name__c,
        ContactID__c,
        Contacts_Origin__c,
        Conversion_Origin__c,
        Count_of_LN_Field_Failures__c,
        CPNI_Opt_In__c,
        Create_PCF_E_Sign_Live_Package__c,
        Created_From_Portal__c,
        CreatedById,
        CreatedDate,
        Customer_Paid_for_Phone__c,
        Customer_Segmentation__c,
        Date_of_Birth__c,
        Date_of_Service_Initiation__c,
        DateCreated__c,
        Days_in_PCF_Queue__c,
        Deactivated__c,
        Deactivated_Date__c,
        Deactivation_Reason__c,
        Default_Text__c,
        Department,
        Description,
        Device_Status__c,
        Disposition_Code__c,
        Do_not_Create_Retention_Case__c,
        DOB_Validated__c,
        DOB_Year__c,
        Document_Remediation_Status__c,
        DoNotCall,
        E_Disclosure__c,
        E_Disclosure_opt_out__c,
        E_Sign_Live_Package_Status__c,
        Eloqua_Status__c,
        Email,
        EmailBouncedDate,
        EmailBouncedReason,
        ESL_Signing_URL__c,
        FacebookLeadID__c,
        Fax,
        Fax_Sent__c,
        Fax_Status__c,
        FBID__c,
        First_Billable_Call__c,
        Future_service__c,
        FirstName,
        Has_Hearing_aide__c,
        Has_Hearing_loss__c,
        Has_home_computer__c,
        Has_home_phone_line__c,
        Has_internet__c,
        Has_Other_Address__c,
        Has_smart_phone__c,
        HasOptedOutOfEmail,
        HasOptedOutOfFax,
        HCP_Opted_Out__c,
        HCP_requested_PCF_MRF_by_Fax_only__c,
        Health_Care_Professional__c,
        Health_Care_Professional_City__c,
        Health_Care_Professional_Email__c,
        Health_Care_Professional_Fax__c,
        Health_Care_Professional_Name__c,
        Health_Care_Professional_Phone__c,
        Health_Care_Professional_State__c,
        Health_Care_Professional_Street_Address__c,
        Health_Care_Professional_Title__c,
        Health_Care_Professional_ZIP__c,
        Hearing_Professional__c,
        Hearing_professional_Account__c,
        HomePhone,
        Id,
        IndividualId,
        Internet_Service_Provider__c,
        Internet_Service_Type__c,
        INVOCA_FOR_SF__TextPhone__c,
        Is_Batch_Loaded__c,
        Is_Campaign_Member__c,
        Is_Create_Case_In_72_Hours__c,
        Is_Lead_Converted__c,
        Is_Marketing_Consent__c,
        IsDeleted,
        IsEmailBounced,
        IsFBUser__c,
        ISS__c,
        Jigsaw,
        JigsawContactId,
        Labor_Source__c,
        LaborSourceForListViews__c,
        Last_4_of_SSN__c,
        LanguagePreference__c,
        Last_Check_in__c,
        Last_Retention_Closed_Date__c,
        Last_Survey_Date__c,
        LastActivityDate,
        LastCURequestDate,
        LastCUUpdateDate,
        LastName,
        LastReferencedDate,
        LastUpdated__c,
        LastViewedDate,
        Latest_PCF_Approval__c,
        Latest_PCF_Collection__c,
        Latest_Retention_Detail_Date__c,
        LeadSource,
        Legacy_Created_By__c,
        Legacy_Created_Date__c,
        Legacy_Has_Certification_Form_on_File__c,
        Legacy_ID__c,
        Legacy_Medical_Release_Form_on_file__c,
        Legacy_Owner_ID__c,
        Lexis_Nexis_Bypassed__c,
        Lexis_Nexis_Error_Descriptions__c,
        Lexis_Nexis_Validation_Last_Attempt__c,
        Lifetime_Billable_Mins__c,
        MailingAptUnitSuite__c,
        MailingCity,
        MailingCountry,
        MailingGeocodeAccuracy,
        MailingLatitude,
        MailingLongitude,
        MailingPostalCode,
        MailingState,
        MailingStreet,
        Marketing_LeadId__c,
        MasterRecordId,
        Max_Check_in__c,
        Max_Date_CheckIn__c,
        Medical_Release_Form__c,
        Medical_Release_Form_on_file__c,
        Medical_Release_Form_on_file_Child__c,
        MiddleName,
        MobilePhone,
        Modem_router_type__c,
        Most_Recent_Billable_Call__c,
        Most_Recent_e_SignLive_Package__c,
        MTD_Billable_Mins__c,
        Name,
        Name_Validated__c,
        No_Healthcare_Professional__c,
        No_Valid_Email_Address__c,
        Non_Customer__c,
        Number_Acquisition_Fee__c,
        Number_Acquisition_Fee_Not_Paid_Reason__c,
        Number_of_Active_Assets__c,
        Number_of_Clarity_Devices__c,
        Number_of_LN_Attempts__c,
        Open_Retention_Case__c,
        Open_Welcome_Call_Case__c,
        OSS__c,
        Other_Address_Validated__c,
        OtherCity,
        OtherCountry,
        OtherGeocodeAccuracy,
        OtherLatitude,
        OtherLongitude,
        OtherPhone,
        OtherPostalCode,
        OtherState,
        OtherStreet,
        OwnerId,
        Pardot_Do_Not_Email__c,
        Passed_Lexis_Nexis_Validation__c,
        Passed_Lexis_Nexis_Validation_DateTime__c,
        Password__c,
        PCF_Approved__c,
        PCF_E_mail_Sent__c,
        PCF_Form__c,
        PCF_Form_on_file__c,
        PCF_Icon__c,
        PCF_Last_Email__c,
        PCF_Last_Fax__c,
        PCF_Queued_Date__c,
        PCF_Required_Fields_Message__c,
        PCF_Required_Fields_Missing__c,
        PCF_Status__c,
        PCF_Unsigned_Form__c,
        PCF_Warning_Fields__c,
        PCF_Warning_Fields_Message__c,
        Phone,
        Phone_Location__c,
        Phone_Service_Provider__c,
        Phone_type__c,
        Phone_Validated__c,
        PhotoUrl,
        pi__campaign__c,
        pi__comments__c,
        pi__conversion_date__c,
        pi__conversion_object_name__c,
        pi__conversion_object_type__c,
        pi__created_date__c,
        pi__first_activity__c,
        pi__first_search_term__c,
        pi__first_search_type__c,
        pi__first_touch_url__c,
        pi__grade__c,
        pi__last_activity__c,
        pi__Needs_Score_Synced__c,
        pi__notes__c,
        pi__pardot_hard_bounced__c,
        pi__Pardot_Last_Scored_At__c,
        pi__score__c,
        pi__url__c,
        pi__utm_campaign__c,
        pi__utm_content__c,
        pi__utm_medium__c,
        pi__utm_source__c,
        pi__utm_term__c,
        Preferred_Name__c,
        PrimaryNumber__c,
        PrimaryNumber_Invalid__c,
        Prior_Month_Billable_Mins__c,
        Process_PCF_Approval__c,
        Product__c,
        Qualified__c,
        rcsfl__SendSMS__c,
        rcsfl__SMS_Number__c,
        Reason_for_Call__c,
        Receiving_Surveys__c,
        RecordTypeId,
        RecordWarning__c,
        RefNumber__c,
        Region__c,
        RegistrationType__c,
        Related_To_User__c,
        RelayType__c,
        Remediation_Started_DateTime__c,
        Remove_from_Eloqua__c,
        Removed_DIDs__c,
        ReportsToId,
        Retention_Case_Created_Date__c,
        Router_Password__c,
        Router_Provided__c,
        Router_SSID__c,
        Salutation,
        SecondaryNumber__c,
        SecondaryNumber_Invalid__c,
        Silanis_Fast_Track_Id__c,
        Smart_Phone_Type__c,
        Special_Instructions__c,
        SSN_Validated__c,
        Suffix,
        Survey_response_received__c,
        Survey_Sent__c,
        Survey_Sent_Date__c,
        TertiaryNumber__c,
        TertiaryNumber_Invalid__c,
        Test_Location__Latitude__s,
        Test_Location__Longitude__s,
        Time_Trigger_5_mins__c,
        Title,
        Total_Lifetime_Billable_Mins__c,
        Tribal_ID_Number__c,
        TRS_URD_ID__c,
        Type__c,
        Type_of_Phone__c,
        TZIPCode__c,
        Update_To_CCWS__c,
        Updated_Last_Retention_CloseDate__c,
        URD_Consent__c,
        utm_campaign__c,
        utm_content__c,
        utm_medium__c,
        utm_source__c,
        utm_term__c,
        Validation_Failed_On__c,
        validForAPI__c,
        Verification_Score__c,
        Voicemail_PIN__c,
        Want_to_create_case__c,
        Welcome_Email_Sent__c,
        WiFi_Extender_Provided__c,
        Hash_Value,
        Terms_of_Service_On__c,
        Number_of_Portal_IDV_Attempts__c,
        Archive__c,
        Platform_Region__c,
        TableID
    FROM {table_name}
    WHERE CAST(CreatedDate AS DATE) >= '2023-01-01'
    AND CAST(CreatedDate AS DATE) < '2023-01-03'
"""


def get_provoke_sf_asset_data(table_name):
    return f"""
    SELECT
        AccountId, AssetLevel, AssetProvidedById, AssetServicedById, CB_active__c,
        CB_deviceID_userID__c, CB_userID__c, CC_Voice_Number__c, CCWSUnpairComplete__c,
        Channel__c, City__c, Claris_Status__c, configVersion__c, Connection_Type__c,
        ContactId, Country__c, CountryCode__c, CreatedById, CreatedDate,
        DateCreated__c, Deleted__c, Deleted_Date__c, Description,
        Device_Deactivation_Reason__c, DeviceID__c, DeviceUserID__c,
        Dossier_ContactID__c, FCC_Label_Delivery_Method__c, Id, Identifier__c,
        inClaris__c, InstallDate, IsCompetitorProduct, IsDeleted, IsInternal,
        Last_Check_in__c, LastReferencedDate, LastUpdated__c, LastViewedDate,
        Legacy_ID__c, LegacyCreatedbyID__c, Legacycreateddate__c, Name,
        Number__c, OwnerId, Paired_Date__c, ParentId, PartnerCode__c,
        POMStatus__c, Price, Product2Id, ProductCode, ProductDescription,
        ProductFamily, PurchaseDate, Quantity, RecordTypeId, RootAssetId,
        SerialNumber, Service_Limitation_IP_Address__c, Service_Limitation_TimeStamp__c,
        State_Province__c, Status, StockKeepingUnit, Street__c, Type__c,
        UsageEndDate, utm_campaign__c, utm_content__c, utm_medium__c,
        utm_source__c, utm_term__c, X911_Apt__c, X911_City__c,
        X911_Country__c, X911_LocationID__c, X911_Postal_Code__c,
        X911_State__c, X911_Street__c, Zip_Postal_Code__c
    FROM {table_name}
    WHERE cast(CreatedDate as date) >= '2025-09-04'
    AND cast(CreatedDate as date) < '2025-09-05'
    """


def get_provoke_sf_campaign_data(table_name):
    return f"""
    SELECT
        Account__c, Actual_Average_Age__c, Actual_Monthly_Revenue__c,
        Actual_Number_of_Attendees_Over_Age_65__c, Actual_Orders__c, ActualCost,
        AmountAllOpportunities, AmountWonOpportunities, Average_Age__c,
        BudgetedCost, Campaign_Expenses__c, Campaign_Record_Type_Name__c,
        Campaign_ROI__c, CampaignMemberRecordTypeId, Canceled_Orders__c,
        Cancellation_Reason__c, Channel__c, ClearCaptions_Budgeted_Cost__c,
        ClearCaptions_Expected_Monthly_Revenue__c, Competitors_There__c,
        Completed_Orders__c, CreatedById, CreatedDate, Date_Last_Contacted__c,
        Date_of_PCF_Processing_put_in_Place__c, Date_or_Planned_Date_of_Demo_Kit_Install__c,
        Demographic__c, Description, Electricity__c, Electricity_Amount__c,
        End_Time_Local__c, EndDate, EndDateAdd14__c, Estimated_Orders__c,
        Event_POC__c, Event_POC_Email__c, Event_Request_Status__c, Event_Type__c,
        Event_Well_Attended__c, ExpectedResponse, ExpectedRevenue, Expo_Kit__c,
        Furniture__c, Good_Booth_Location__c, Gross_Sales__c, HierarchyActualCost,
        HierarchyAmountAllOpportunities, HierarchyAmountWonOpportunities,
        HierarchyBudgetedCost, HierarchyExpectedRevenue, HierarchyNumberOfContacts,
        HierarchyNumberOfConvertedLeads, HierarchyNumberOfLeads,
        HierarchyNumberOfOpportunities, HierarchyNumberOfResponses,
        HierarchyNumberOfWonOpportunities, HierarchyNumberSent, I_am_POC__c,
        Id, Industry__c, Is_Approved__c, IsActive, IsDeleted, Large_Event__c,
        LastActivityDate, LastReferencedDate,
        LastViewedDate, Legacy_ID__c, Legacy_Owner_ID__c, LegacyCreatedbyID__c,
        Legacycreateddate__c, Light_Penn_Provided__c, Local_Event__c,
        Location__c, Location_City__c, Location_Postal_Code__c, Location_State__c,
        Location_Street_Address__c, Name, Next_Step_Description__c,
        Number_of_Attendees__c, Number_of_Demo_Kits__c,
        Number_of_People_over_age_65__c, NumberOfContacts, NumberOfConvertedLeads,
        NumberOfLeads, NumberOfOpportunities, NumberOfResponses,
        NumberOfWonOpportunities, NumberSent, Orders_revenue__c, Other__c,
        Other_Comments__c, OwnerId, ParentId, Payment_Due_Date__c,
        Payment_Status__c, Payment_submitted_on__c, Payment_Type__c,
        PCF_Processing__c, Placement__c, Planned_Average_Age__c,
        Planned_Expected_Attendees__c, Planned_Number_of_attendees_over_age_65__c,
        Planned_Number_of_Referrals_a_Month__c, POC_Region__c, Quality_Rank__c,
        Receipt_Status__c, RecordTypeId, RefNumber__c, Registration__c,
        Registration_Due_Date__c, Registration_Submitted__c,
        Registration_Submitted_on__c, Sales_Stage__c, Scheduled_Orders__c,
        Secondary_Event_POC__c, Secondary_Event_POC_Email__c, Setup__c,
        Should_We_Attend_Next_Year__c, Should_we_go_again__c, Social_Media_Platform__c,
        Sponsorship__c, Sponsorship_Amount__c, Start_Time_Local__c, StartDate,
        Status, Sub_Channel__c, Total__c,
        Training_Date_or_Planned_Training_Date__c, Type, Type_of_Demo_Kits__c,
        Urgent_Event_Request__c, Was_Event_Attended_by_Our_Demographic__c,
        Weather__c, Cable_Provider__c, Creative__c,
        Market__c, Phone__c, pi__Pardot_Campaign_Id__c, pi__Pardot_Has_Dependencies__c,
        Station_Type__c, HierarchyTotalEmailsDelivered, HierarchyTotalFormSubmissions,
        HierarchyTotalFormViews, HierarchyTotalLandingPageFormSubmissions,
        HierarchyTotalLandingPageViews, HierarchyUniqueEmailOpens,
        HierarchyUniqueEmailTrackedLinkClicks, HierarchyUniqueMarketingLinkClicks,
        TenantId, TotalEmailsDelivered, TotalFormSubmissions, TotalFormViews,
        TotalLandingPageFormSubmissions, TotalLandingPageViews, UniqueEmailOpens,
        UniqueEmailTrackedLinkClicks, UniqueMarketingLinkClicks, PurchaseGroup__c
    FROM {table_name}
    """


def get_provoke_sf_order_data(table_name):
    return f"""
    SELECT
        Account__c, AccountId, ActivatedById, ActivatedDate, BillingCity,
        BillingCountry, BillingGeocodeAccuracy, BillingLatitude, BillingLongitude,
        BillingPostalCode, BillingState, BillingStreet, BillToContactId, Campaign__c,
        Case__c, Channel__c, Channel_del__c, CompanyAuthorizedById, CompanyAuthorizedDate,
        Contact__c, Contact_Email__c, ContractId, Created_From_Portal__c, CreatedById,
        CreatedDate, Customer_City__c, Customer_Email__c, Customer_Name__c,
        Customer_Number__c, Customer_Phone__c, Customer_State__c, Customer_Street__c,
        Customer_ZipCode__c, CustomerAuthorizedById, CustomerAuthorizedDate,
        Delivered_Date__c, Description, EffectiveDate, Employee__c, EndDate, From__c,
        Fulfillment__c, Id, Inside_Sales_Rep__c, IsDeleted, IsReductionOrder,
        LastReferencedDate, LastViewedDate,
        Legacy_Order_ID__c, LegacyCreatedbyID__c, Legacycreateddate__c, Name,
        OpportunityId, Order_Comments__c, OrderNumber, OrderReferenceNumber,
        OriginalOrderId, OwnerId, Paired__c, Paired_Date__c, PoDate, PoNumber,
        Pricebook2Id, QuoteId, RecordTypeId, Refund_Requested__c, Replacement_Required__c,
        Reported_Device_Condition__c, RMA_Comments__c, RMA_Number__c, RMA_Reason__c,
        RMA_Type__c, Sent_to_GP__c, Ship_To_Name__c, Shipping_Date__c,
        Shipping_Method__c, Shipping_Name__c, Shipping_Notification_Email__c,
        Shipping_Notification_Phone__c, Shipping_Phone_Number__c, Shipping_Type__c,
        ShippingCity, ShippingCountry, ShippingGeocodeAccuracy, ShippingLatitude,
        ShippingLongitude, ShippingPostalCode, ShippingState, ShippingStreet,
        ShipToContactId, Status, StatusCode, Technician__c, To__c,
        TotalAmount, Tracking_Link__c, Tracking_Number__c, Tracking_URL__c, Type,
        utm_campaign__c, utm_content__c, utm_medium__c, utm_source__c, utm_term__c,
        Vendor_Order_Date__c, Vendor_Order_Number__c,
        Rejected_Reason__c, Related_Order__c, RMA_Asset__c, Shipping_Address_Verified__c,
        Apt_Unit_Suit__c, Date_of_Life_Event__c, PPML_Status__c, Return_Method__c,
        Return_Type__c, RMA_is_due_to_Life_Event_Qualification_s__c, RMA_Reason_Flow__c,
        Shipped_ESN__c, Lead_Source__c, X3PL_Provider_Location__c, Qualification_Status__c,
        Address_Status__c, Reshipment_Comments__c, Reshipment_Reason__c
    FROM {table_name}
    WHERE cast(CreatedDate as date) >= '2025-09-01'
    AND cast(CreatedDate as date) < '2025-09-10'
    """


def get_provoke_sf_orderitem_data(table_name):
    return f"""
    SELECT
        AvailableQuantity, Completed_Date__c, CreatedById, CreatedDate, Delivered_Date__c,
        Description, EndDate, Id, IsDeleted, Item_Code__c, Item_Name__c, Legacy_CreatedById__c, Legacy_CreatedDate__c, Legacy_ID__c,
        ListPrice, Order_Line_Item_Status__c, OrderId, OrderItemNumber, OriginalOrderItemId,
        PricebookEntryId, Product2Id, Product__c, Quantity, QuoteLineItemId, Serial_Number__c,
        ServiceDate, Shipped_Date__c, TotalPrice, Tracking_Number__c,
        UnitPrice
    FROM {table_name}
    WHERE cast(CreatedDate as date) >= '2025-09-01'
    AND cast(CreatedDate as date) < '2025-09-10'
    """


def get_provoke_sf_product2_data(table_name):
    return f"""
    SELECT
        CCWS_Device_Type_Code__c, CreatedById, CreatedDate, Description, DisplayUrl,
        ExternalDataSourceId, ExternalId, Family, Id, Is_Default_Product__c,
        Is_Portal_Product__c, IsActive, IsArchived, IsDeleted,
         LastReferencedDate, LastViewedDate, Legacy_CreatedbyId__c,
        Legacy_CreatedDate__c, Legacy_Product_ID__c, Name, ProductCode,
        QuantityUnitOfMeasure, StockKeepingUnit
    FROM {table_name}
    """


CUSTOMER_CONTACT_QUERY = """
                         SELECT Id, Deactivated__c
                         FROM Salesforce.dbo.SF_Contact
                         WHERE Id IN ({ids}) \
                         """

CUSTOMER_ASSET_QUERY = """
                       SELECT Id, Deleted__c
                       FROM Salesforce..SF_Asset
                       WHERE Id IN ({ids}) \
                       """

EMPLOYEE_CONTACT_QUERY = """
                         SELECT Id, Deactivated__c
                         FROM Salesforce.dbo.SF_Contact
                         WHERE Id IN ({ids}) \
                         """

EMPLOYEE_ASSET_QUERY = """
                       SELECT Id, Deleted__c
                       FROM Salesforce..SF_Asset
                       WHERE Id IN ({ids}) \
                       """


def get_soa_gold_data(table_name):
    return f"""
SELECT [ProviderID]
      ,[ReportingDate]
      ,[NumUnansweredWithinBenchmark]
      ,[NumUnansweredAboveBenchmark]
      ,[NumAnsweredWithinBenchmark]
      ,[NumAnsweredAboveBenchmark]
      ,[CompensableMintues]
      ,[DailyCallCount]
      ,[DailySOAPercentage]
  FROM {table_name}
  where [ReportingDate]  between '05/01/2025' and '05/31/2025' 
  order by [ReportingDate]"""


def get_cdr_gold_data(disposition):
    return f"""
SELECT [HandOffTime] as [HandoffTime]
      ,[CenterID]
      ,[CallID]
      ,C.legacyConvoID as [ConversationID] --[ConvoID]
      ,[CAID]
      ,[HearingCaller]
    --  ,[TRSUserLogin]
      ,[TRSUserIP] as [TSRUserIP]
      ,[TRSUserTDN] as [TSRUserTDN]
      ,Null as [URL]
      ,[HearingTN]
  --    ,[HearingIP]
      ,[SessionStartTime]
      ,[ConversationStartTime]
      ,[ConversationEndTime]
      ,[IncomingCallEnd]
      ,[SessionEndTime]
      ,[Disposition]
      ,[DeviceID]
      ,[Technology]
      ,[TotalConversationMinutes]
      ,[TotalSessionMinutes]
  FROM GOLD.[billing].[CDR] G
  JOIN Silver.[billing].cdr_cleanse C ON C.convoID =G.ConvoID
  where [Disposition]='{disposition}'
  and cast([HandOffTime] as date)='05/01/2025'
  order by [CallID]"""


def get_cdri_gold_data():
    return f"""SELECT  
       [HandOffTime] as HandoffTime
	  ,null as [TransactionID]
      ,[CenterID]
      ,[CallID]
      ,C.legacyConvoID as [ConversationID]
      ,[CAID]
      ,[HearingCaller]
      ,[TRSUserLogin]
      ,[TRSUserIP] as [TSRUserIP]
      ,[TRSUserTDN] as [TSRUserTDN]
      ,null as [URL]
      ,[HearingTN]
      ,null as [HearingIP]
      ,[SessionStartTime]
      ,[ConversationStartTime]
      ,[ConversationEndTime]
      ,[IncomingCallEnd]
      ,[SessionEndTime]
      ,[Disposition]
      ,[DeviceID]
      ,[Technology]
      ,[TotalConversationMinutes]
      ,[TotalSessionMinutes]
  FROM GOLD.[billing].[CDR] G
  JOIN Silver.[billing].cdr_cleanse C ON C.convoID =G.ConvoID
  where G.[CenterID]=3454
and cast([HandOffTime] as date)='05/01/2025' """


def get_cntr_gold_data():
    return f"""
select [ProviderID]
      ,[CenterID]
      ,[Address1]
      ,[Address2]
      ,[City]
      ,[StateCode]
      ,[ZipCode]
      ,[CountryCode]
      ,[ManagerName]
      ,[ManagerTitle]
      ,[Phone_Number] as [Phone Number]
      ,[ManagerEmail]
      ,[TTY]
      ,[CTS]
      ,[STS]
      ,[IPRelay]
      ,[IPCTS]
      ,[VRS]
      ,[NumberCA_Manager]
      ,[NumberCAOn]
      ,[Date_Center_Opened]
      ,[Date_Center_Closed]
      from(
SELECT *,
      RANK() OVER (PARTITION BY [CenterID] ORDER BY [_watermark] DESC) AS rank_no
  FROM [Gold].[billing].[CNTR])ranked
  where rank_no = 1
      Order by Phone_Number"""


def get_log_gold_data(table_name):
    return f"""
SELECT [ProviderID]
      ,[UserID]
      ,[StartDate]
      ,[EndDate]
  FROM {table_name}
where StartDate='05/01/2025'
order by UserID"""


def get_esn_iesn_gold_data(table_name):
    return f"""
SELECT [ProviderID]
      ,[ESN]
      ,[StartDate]
      ,[EndDate]
  FROM {table_name}
  where StartDate='05/01/2025'"""


def get_ipas_gold_data():
    return f"""
SELECT  [ProviderID]
      ,[IPAddress]
      ,[StartDate]
      ,[EndDate]
  FROM (
SELECT *,
      RANK() OVER (PARTITION BY [IPAddress] ORDER BY [_watermark] DESC) AS rank_no
  FROM GOLD.[billing].[IPAS])ranked
  where rank_no = 1"""

def get_nums_gold_data():
    return f"""
    select 
  distinct R.[ProviderID] as [Provider ID],R.[TelephoneNumber] as [Telephone Number],R.StartDate as [Start Date], R.EndDate as [End Date]
from GOLD.[billing].NUMS as R
join (
    select [ProviderID],[TelephoneNumber],StartDate,EndDate, max(PipelineStartTime) PipelineStartTime
    from GOLD.[billing].NUMS
    group by [ProviderID],[TelephoneNumber],StartDate, EndDate
    ) latest
    on  R.StartDate = latest.StartDate 
    and R.EndDate = latest.EndDate
    and R.PipelineStartTime = latest.PipelineStartTime
where cast(R.StartDate as date) <= '2025-05-31' 
order by
    [Provider ID],[Telephone Number],[Start Date],[End Date]"""


CONSENSUS_QUERY = """
                  SELECT *
                  FROM Reports.dbo.ccProjectionData
                  WHERE CAST(datadate AS DATE) >= '{datadate}'
                    AND InitiatedDate = '{initiated_date}'
                    AND scenarioid = {scenarioid}
                    AND (SessionTime_Mins
                      < ConvoTime_Mins
                     OR ConvoTime_Mins
                      < ConvoTimeBillable_Mins) \
                  """

CONSENSUS_DUPLICATE_CHECK = """
                            SELECT InitiatedDate,
                                   DataDate,
                                   ScenarioID,
                                   Call_Type,
                                   ISNULL(ProviderID, 1) AS ProviderID,
                                   ISNULL(RegionID, 1)   AS RegionID,
                                   COUNT(*)              AS DuplicateCount
                            FROM Reports.dbo.ccProjectionData
                            WHERE ScenarioID = {scenarioid}
                            GROUP BY
                                InitiatedDate,
                                DataDate,
                                ScenarioID,
                                Call_Type,
                                ISNULL(ProviderID, 1),
                                ISNULL(RegionID, 1)
                            HAVING COUNT (*) > 1
                            ORDER BY DuplicateCount DESC; \
                            """


def get_asr_cdr_data_source():
    return f"""
select t.YR, t.MT, t.DY ,count(distinct sessionID) as cnt from (
select 
YEAR(cast([notificationReceivedTime] as date)) as YR, 
Month(cast( [notificationReceivedTime] as date)) as MT,
Day(cast( [notificationReceivedTime] as date)) as DY,
sessionID
from [Couchbase].[dbo].[asr_cdr] ) t
group by t.YR , t.MT,t.DY
having t.YR>='2025' and t.MT in ('5','6', '7','8','9')-- and --t.Dy>='11'
"""

def get_asr_cdr_data_target():
    return f"""
select t.YR, t.MT ,t.DY,
count(distinct sessionID) as cnt
from (
select 
YEAR(cast(DATEADD(SECOND, convert(bigint,notificationReceivedTime)/1000, '19700101') as date)) as YR, 
Month(cast(DATEADD(SECOND, convert(bigint,notificationReceivedTime)/1000, '19700101') as date)) as MT,
Day(cast(DATEADD(SECOND, convert(bigint,notificationReceivedTime)/1000, '19700101') as date)) as DY,
sessionID
from [Bronze].[couchbase].[asrCaptionRecords] ) t
group by t.YR , t.MT,t.DY
having t.YR>='2025' and t.MT in ('5','6','7','8','9')-- and t.Dy>='11'
"""

def get_cdr_couchbase_datewise_source_data():
    return f"""
    select t.YR, t.MT, t.DT, t.HR , sessionID  from (
select
YEAR(cast( [start_time] as date)) as YR,
Month(cast( [start_time] as date)) as MT,
Day(cast( [start_time] as date)) as DT,
DATEPART(HOUR, [start_time]) AS HR,
sessionID
from [CC_CDR].[dbo].[Captions_Call_Header]
 --where cast([start_time] as Date) >= '2025-04-10'
 ) t
where t.YR='2025' and t.MT='5' and t.DT='29' and t.HR='20'
    """

def get_cdr_couchbase_datewise_target_data():
    return f"""
    SELECT 
    t.YR, 
    t.MT, 
    t.DT, 
    t.HR, 
    sessionID
FROM (
    SELECT 
        YEAR(CAST(DATEADD(SECOND, [startTime] / 1000, '19700101') 
             AT TIME ZONE 'UTC' 
             AT TIME ZONE 'Pacific Standard Time' AS datetime)) AS YR,

        MONTH(CAST(DATEADD(SECOND, [startTime] / 1000, '19700101') 
              AT TIME ZONE 'UTC' 
              AT TIME ZONE 'Pacific Standard Time' AS datetime)) AS MT,

        DAY(CAST(DATEADD(SECOND, [startTime] / 1000, '19700101') 
            AT TIME ZONE 'UTC' 
            AT TIME ZONE 'Pacific Standard Time' AS datetime)) AS DT,

        DATEPART(HOUR, CAST(DATEADD(SECOND, [startTime] / 1000, '19700101') 
                     AT TIME ZONE 'UTC' 
                     AT TIME ZONE 'Pacific Standard Time' AS datetime)) AS HR,

        sessionID
    FROM [Bronze].[couchbase].[cdr]
) t
where t.YR='2025' and t.MT='5' and t.DT='29' and t.HR='20'
--GROUP BY t.YR, t.MT, t.DT, t.HR
    """