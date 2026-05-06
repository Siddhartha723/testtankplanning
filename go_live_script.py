import os
from datetime import datetime
from pathlib import Path

import pandas as pd
import sqlalchemy
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from tool.backend import get_odbc_driver

sql_engine_test: sqlalchemy.Engine
sql_engine_prod: sqlalchemy.Engine

if __name__ == '__main__':
    load_dotenv()
    uid_test = os.getenv("USER_TEST")
    pwd_test = os.getenv("PWD_TEST")

    uid_prod = os.getenv("USER_PROD")
    pwd_prod = os.getenv("PWD_PROD")

    odbc_string_test = f'Driver=$sql_driver$;Server=tcp:az-ps-pr-sql-001.database.windows.net;Encrypt=Yes;Database=AZ-SD-TS-TankPlanning;UID={uid_test};PWD={pwd_test};'
    odbc_string_prod = f'Driver=$sql_driver$;Server=tcp:az-ps-pr-sql-002.database.windows.net;Encrypt=Yes;Database=AZ-SD-PR-TankPlanning;UID={uid_prod};PWD={pwd_prod};'

    odbc_string_test = odbc_string_test.replace('$sql_driver$', get_odbc_driver())
    odbc_string_prod = odbc_string_prod.replace('$sql_driver$', get_odbc_driver())

    test_url = URL.create(drivername="mssql+pyodbc", query={'odbc_connect': odbc_string_test})
    prod_url = URL.create(drivername="mssql+pyodbc", query={'odbc_connect': odbc_string_prod})

    sql_engine_test = create_engine(test_url, fast_executemany=True)
    sql_engine_prod = create_engine(prod_url, fast_executemany=True)

    ####################################################################################################################

    """
    Part 1 - Backup and tables
    """

    """

    SELECT * INTO BOMListBackup_26092023 FROM BOMList;
    SELECT * INTO ProductMasterDataBackup_26092023 FROM ProductMasterData;
    SELECT * INTO ProductSequenceBackup_26092023 FROM ProductSequence;
    SELECT * INTO ReleasedFlowTasksBackup_26092023 FROM ReleasedFlowTasks;
    SELECT * INTO ReleasedStockTasksBackup_26092023 FROM ReleasedStockTasks;
    SELECT * INTO ReleasedNonTasksBackup_26092023 FROM ReleasedNonTasks;
    SELECT * INTO ResourceCapacityBackup_26092023 FROM ResourceCapacity;
    SELECT * INTO ResourceConnectionsBackup_26092023 FROM ResourceConnections;
    SELECT * INTO ResourceMasterDataBackup_26092023 FROM ResourceMasterData;
    SELECT * INTO ResourceViewsBackup_26092023 FROM ResourceViewsBackup;
    SELECT * INTO TablePrettyNamesBackup_26092023 FROM TablePrettyNames;
    SELECT * INTO ColorCodesBackup_26092023 FROM ColorCodes;
    SELECT * INTO ProcessOrderRequestsBackup_26092023 FROM ProcessOrderRequests;
    SELECT * INTO ReleaseIDsBackup_26092023 FROM ReleaseIDs;


    DROP TABLE ResourceViews;
    DROP TABLE ProductSequence;
    DROP TABLE ResourceConnections;
    DROP TABLE ReleasedStockTasks;
    DROP TABLE ReleasedFlowTasks;
    DROP TABLE ReleasedNonTasks;
    DROP TABLE ResourceCapacity;
    DROP TABLE BOMList;
    DROP TABLE ProductMasterData;
    DROP TABLE ResourceMasterData;
    DROP TABLE TablePrettyNames;
    DROP TABLE ColorCodes;




    CREATE TABLE "ColorCodes" (
        "color_code"	NVARCHAR(50) NOT NULL,
        "r"	INT NOT NULL,
        "g"	INT NOT NULL,
        "b"	INT NOT NULL,
        "text" NVARCHAR(50) NOT NULL,
        PRIMARY KEY (color_code)
    );




    CREATE TABLE "ProcessStepTypes" (
        "step_id" INT IDENTITY(1,1),
        "step_name" NVARCHAR(50) NOT NULL,
        "view_rank" INT NOT NULL
        PRIMARY KEY (step_id)
    );




    CREATE TABLE "ResourceMasterData" (
        "resource_id" NVARCHAR(50) NOT NULL,
        "resource_name"	NVARCHAR(MAX) NOT NULL,
        "open_from"	CHAR(8),
        "open_to" CHAR(8),
        "resource_type" NVARCHAR(50) NOT NULL,
        "capacity_m3" FLOAT,
        "hours_before_cip" FLOAT,
        "color_code" NVARCHAR(50) NOT NULL,
        "sort_key" INT NOT NULL,
        "add_separator_line" BIT NOT NULL,
        "process_step_type" INT
        PRIMARY KEY (resource_id),
        FOREIGN KEY (color_code)
        REFERENCES ColorCodes(color_code),
        FOREIGN KEY (process_step_type)
        REFERENCES ProcessStepTypes(step_id)
    );

    CREATE TABLE "ProductMasterData" (
        "product_id"	NVARCHAR(50) NOT NULL,
        "product_name"	NVARCHAR(MAX) NOT NULL,
        "product_short_name" NVARCHAR(MAX) NOT NULL,
        "type"	NVARCHAR(50),
        "kg_per_liter"	FLOAT,	
        "primary_resource"	NVARCHAR(50) NOT NULL,
        "storage_step" INT,
        "exclude_from_process_order_creation" BIT NOT NULL
        PRIMARY KEY (product_id),
        FOREIGN KEY (primary_resource)
        REFERENCES ResourceMasterData(resource_id),
        FOREIGN KEY (storage_step)
        REFERENCES ProcessStepTypes(step_id)
    );

    CREATE TABLE "BOMList" (
        "product_id" 	NVARCHAR(50) NOT NULL,
        "main_product"	NVARCHAR(50) NOT NULL,
        "product_sequence_group" NVARCHAR(50) NOT NULL,
        "child"	NVARCHAR(50),
        "bom_1000_kg" FLOAT,
        "color_code" NVARCHAR(50),
        "minimum_idle_time_hours" FLOAT,
        "volume_based_idle_time_hour_per_ton" FLOAT,
        "enable_empty_before_filling" BIT,
        "cip_required" BIT,
        "fill_level_adjustment_pct"	FLOAT
        PRIMARY KEY (product_id, main_product),
        FOREIGN KEY (product_id)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (child)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (color_code)
        REFERENCES ColorCodes(color_code),
        FOREIGN KEY (child)
        REFERENCES ProductMasterData(product_id)
    );


    CREATE TABLE "ResourceCapacity" (
        "product_id" NVARCHAR(50) NOT NULL,
        "resource_id" NVARCHAR(50) NOT NULL,
        "sap_process_order_type" NVARCHAR(50) NOT NULL,
        "sap_production_version" NVARCHAR(50) NOT NULL,
        "sap_operation_number" NVARCHAR(50) NOT NULL,
        "capacity_kg_per_h"	FLOAT NOT NULL,
        FOREIGN KEY (product_id)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id)
    );


    CREATE TABLE "ReleasedFlowTasks" (
        "order_id" NVARCHAR(50),
        "order_id_overwrite" NVARCHAR(50),
        "product_id" NVARCHAR(50),
        "product_id_overwrite" NVARCHAR(50),
        "main_product" NVARCHAR(50),
        "main_product_overwrite" NVARCHAR(50),
        "volume_in_kg" FLOAT,
        "efficiency" FLOAT,
        "resource_id" NVARCHAR(50),
        "start_date_time" DATETIME,
        "end_date_time"	DATETIME,
        "process_order_number" NVARCHAR(50),
        "exclude_from_process_order_creation" BIT,
        "comments" NVARCHAR(MAX),
        "release_id" BIGINT,
        "order_release_id" BIGINT,
        "production_rank" INT,
        "is_deleted" BIT,
        "release_version" DATETIME,
        "ignored_validations" NVARCHAR(MAX),
        "release_user"	NVARCHAR(50),
        "created_date"	DATETIME DEFAULT CURRENT_TIMESTAMP
        FOREIGN KEY (product_id)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (product_id_overwrite)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id)
    );

    CREATE TABLE "ReleasedNonTasks" (
        "start_date_time" DATETIME,
        "end_date_time"	DATETIME,
        "resource_id" NVARCHAR(50),
        "header"  NVARCHAR(MAX),
        "color_code" NVARCHAR(50),
        "comments"	NVARCHAR(MAX),
        "non_task_type" INT,
        "release_id" BIGINT, 
        "is_deleted" BIT,
        "release_version" DATETIME,
        "release_user" NVARCHAR(50),
        "created_date" DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id),
        FOREIGN KEY (color_code)
        REFERENCES ColorCodes(color_code)
    );

    CREATE TABLE "ReleasedStockTasks" (
        "order_id"	NVARCHAR(50),
        "order_id_overwrite" NVARCHAR(50),
        "product_id" NVARCHAR(50),
        "main_product" NVARCHAR(50),
        "volume_in_kg" FLOAT,
        "resource_id" NVARCHAR(50),
        "start_fill_date_time" DATETIME,
        "start_drain_date_time" DATETIME,
        "end_fill_date_time" DATETIME,
        "end_drain_date_time" DATETIME,
        "fill_split_type" INT,
        "drain_split_type" INT,
        "fills_from_release_id" INT,
        "drains_to_release_id" INT,
        "fill_to_max" BIT,
        "comments"	NVARCHAR(MAX),
        "release_id" BIGINT,
        "order_release_id" BIGINT,
        "production_rank" INT,
        "is_deleted" BIT,
        "release_version" DATETIME,
        "ignored_validations" NVARCHAR(MAX),
        "release_user" NVARCHAR(50),
        "created_date" DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (product_id)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id)
    );

    CREATE TABLE "ReleasedBatchJobTasks" (
        "order_id"    NVARCHAR(50),
        "order_id_overwrite"    NVARCHAR(50),
        "product_id"    NVARCHAR(50),
        "main_product"    NVARCHAR(50),
        "volume_in_kg"    FLOAT,
        "efficiency"    FLOAT,
        "resource_id"    NVARCHAR(50),
        "sub_stock_task_release_id" BIGINT,
        "start_date_time"    NVARCHAR(50),
        "end_date_time"    NVARCHAR(50),
        "process_order_number"    NVARCHAR(50),
        "exclude_from_process_order_creation" BIT,
        "comments"    NVARCHAR(MAX),
        "release_id"    BIGINT,
        "order_release_id"    BIGINT,
        "production_rank"    BIGINT,
        "is_deleted"    BIT,
        "release_version"    NVARCHAR(50),
        "ignored_validations"    NVARCHAR(MAX),
        "release_user"    NVARCHAR(50),
        "created_date"    DATETIME DEFAULT CURRENT_TIMESTAMP,
        "product_id_overwrite"    NVARCHAR(50),
        "main_product_overwrite"    NVARCHAR(50),
        FOREIGN KEY (product_id)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (product_id_overwrite)
        REFERENCES ProductMasterData(product_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id)
    );


    CREATE TABLE "ResourceConnections" (
        "resource_id_from" NVARCHAR(50) NOT NULL,
        "resource_id_to" NVARCHAR(50) NOT NULL,
        PRIMARY KEY(resource_id_from, resource_id_to),
        FOREIGN KEY (resource_id_from)
        REFERENCES ResourceMasterData(resource_id),
        FOREIGN KEY (resource_id_to)
        REFERENCES ResourceMasterData(resource_id)
    )


    CREATE TABLE "ProductSequence" (
        "product_sequence_from" NVARCHAR(50) NOT NULL,
        "product_sequence_to" NVARCHAR(50) NOT NULL,
        "resource_id" NVARCHAR(50) NOT NULL,
        PRIMARY KEY(product_sequence_from, product_sequence_to, resource_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id)
    );

    CREATE TABLE "TablePrettyNames" (
        "table_name" NVARCHAR(50) NOT NULL,
        "column_name" NVARCHAR(50) NOT NULL,
        "pretty_name" NVARCHAR(50) NOT NULL,
        PRIMARY KEY (table_name, "column_name")
    );

    CREATE TABLE "ResourceViews" (
        "view_name" NVARCHAR(50) NOT NULL,
        "resource_id" NVARCHAR(50) NOT NULL,
        PRIMARY KEY (view_name, resource_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id)
    );



    CREATE TABLE "ValidStorageProductCombinations" (
        "resource_id" NVARCHAR(50),
        "product_id" NVARCHAR(50),
        PRIMARY KEY (resource_id, product_id),
        FOREIGN KEY (resource_id)
        REFERENCES ResourceMasterData(resource_id), 
        FOREIGN KEY (product_id)
        REFERENCES ProductMasterData(product_id)    
    );



    DROP VIEW vwActiveReleasedFlowTasks;
    DROP VIEW vwActiveReleasedStockTasks;
    DROP VIEW vwActiveReleasedBatchJobTasks;
    DROP VIEW vwMaxReleaseDatetime

    CREATE VIEW vwActiveReleasedFlowTasks
    AS 
    SELECT
        rft.order_id,
        rft.order_id_overwrite,
        rft.product_id,
        rft.product_id_overwrite,
        rft.main_product,
        rft.main_product_overwrite,
        rft.volume_in_kg,
        rft.efficiency,
        rft.resource_id,
        rft.start_date_time,
        rft.end_date_time,
        rft.process_order_number,
        rft.comments,
        rft.production_rank,
        rft.release_id,
        rft.order_release_id,
        rft.ignored_validations
    FROM ReleasedFlowTasks AS rft
    LEFT JOIN
    (
        SELECT
            *,
            ROW_NUMBER() OVER (PARTITION BY order_release_id, release_id ORDER BY release_version DESC) AS rn
        FROM
            (SELECT DISTINCT order_release_id, release_id, release_version FROM ReleasedFlowTasks) AS q
    ) AS rnk ON rft.order_release_id = rnk.order_release_id AND rft.release_id = rnk.release_id AND rft.release_version = rnk.release_version
    WHERE
        rnk.rn = 1
        AND rft.is_deleted = 0
    ;


    CREATE VIEW vwActiveReleasedStockTasks
    AS 
    SELECT
        rst.order_id,
        rst.order_id_overwrite,
        rst.product_id,
        rst.main_product,
        rst.volume_in_kg,
        rst.resource_id,
        rst.start_fill_date_time,
        rst.end_fill_date_time,
        rst.start_drain_date_time,
        rst.end_drain_date_time,
        rst.comments,
        rst.production_rank,
        rst.release_id,
        rst.order_release_id,
        rst.ignored_validations,
        rst.fills_from_release_id,
        rst.drains_to_release_id,
        rst.fill_split_type,
        rst.drain_split_type,
        rst.fill_to_max
    FROM ReleasedStockTasks AS rst
    LEFT JOIN
    (
        SELECT
            *,
            ROW_NUMBER() OVER (PARTITION BY order_release_id, release_id ORDER BY release_version DESC) AS rn
        FROM
            (SELECT DISTINCT order_release_id, release_id, release_version FROM ReleasedStockTasks) AS q
    ) AS rnk ON rst.order_release_id = rnk.order_release_id AND rst.release_id = rnk.release_id AND rst.release_version = rnk.release_version
    WHERE
        rnk.rn = 1
        AND rst.is_deleted = 0
    ;


    CREATE VIEW vwActiveReleasedBatchJobTasks
    AS 
    SELECT
        rbjt.order_id,
        rbjt.order_id_overwrite,
        rbjt.product_id,
        rbjt.product_id_overwrite,
        rbjt.main_product,
        rbjt.main_product_overwrite,
        rbjt.volume_in_kg,
        rbjt.efficiency,
        rbjt.resource_id,
        rbjt.sub_stock_task_release_id,
        rbjt.start_date_time,
        rbjt.end_date_time,
        rbjt.process_order_number,
        rbjt.comments,
        rbjt.production_rank,
        rbjt.release_id,
        rbjt.order_release_id,
        rbjt.ignored_validations
    FROM ReleasedBatchJobTasks AS rbjt
    LEFT JOIN
    (
        SELECT
            *,
            ROW_NUMBER() OVER (PARTITION BY order_release_id, release_id ORDER BY release_version DESC) AS rn
        FROM
            (SELECT DISTINCT order_release_id, release_id, release_version FROM ReleasedBatchJobTasks) AS q
    ) AS rnk ON rbjt.order_release_id = rnk.order_release_id AND rbjt.release_id = rnk.release_id AND rbjt.release_version = rnk.release_version
    WHERE
        rnk.rn = 1
        AND rbjt.is_deleted = 0
    ;

    CREATE VIEW vwMaxReleaseDatetime
    AS
    SELECT DISTINCT release_date, release_user
    FROM 
    (
    SELECT max(release_version) as release_date FROM
    (
    SELECT max(release_version) as release_version from ReleasedFlowTasks
    UNION
    SELECT max(release_version) as release_version from ReleasedStockTasks
    UNION
    SELECT max(release_version) as release_version from ReleasedNonTasks
    UNION
    SELECT max(release_version) as release_version from ReleasedBatchJobTasks
    ) as q
    ) as w 
    LEFT JOIN
    (
    SELECT DISTINCT release_version, release_user from ReleasedFlowTasks
    UNION
    SELECT DISTINCT release_version, release_user from ReleasedStockTasks
    UNION
    SELECT DISTINCT release_version, release_user from ReleasedNonTasks
    UNION
    SELECT DISTINCT release_version, release_user from ReleasedBatchJobTasks
    ) as users ON release_date = users.release_version


    """

    ####################################################################################

    """
    Transfer of master data
    """
    # FIXME: Remove comments
    # tables = [
    #     'ColorCodes',
    #     'ResourceMasterData',
    #     'ProductMasterData',
    #     'BOMList',
    #     'ResourceCapacity',
    #     'ResourceConnections',
    #     'ProductSequence',
    #     'ResourceViews',
    #     'TablePrettyNames'
    # ]
    #
    # process_step_types_df = pd.read_sql(f'SELECT * FROM ProcessStepTypes', sql_engine_test)
    # process_step_types_df[['step_name', 'view_rank']].to_sql(name='ProcessStepTypes',
    #                                                          con=sql_engine_prod,
    #                                                          if_exists='append',
    #                                                          index=False)
    #
    # for table in tables:
    #     prod_df = pd.read_sql(f'SELECT * FROM {table}', sql_engine_test)
    #     # prod_df.drop_duplicates(inplace=True)
    #
    #     prod_df.to_sql(name=table,
    #                    con=sql_engine_prod,
    #                    if_exists='append',
    #                    index=False)

    desktop = Path('C:\\Users\\LAD_EXT_CASCH\\Desktop')
    csv_path = desktop.joinpath('main_product_oversættelse.csv')
    main_product_mapping = pd.read_csv(csv_path, sep=";", dtype={'product_id': str})

    #################################################

    relevant_order_ids_sql = f"SELECT DISTINCT order_release_id, MIN(start_date_time) AS start_date_time, MAX(end_date_time) AS end_date_time " \
                             f"FROM            (SELECT        order_release_id, start_date_time, end_date_time " \
                             f"FROM            dbo.vwActiveReleasedFlowTasks " \
                             f"UNION " \
                             f"SELECT        order_release_id, start_fill_date_time AS start_date_time, end_drain_date_time AS end_date_time " \
                             f"FROM            dbo.vwActiveReleasedStockTasks) AS q " \
                             f"GROUP BY order_release_id "

    relevant_ids = pd.read_sql(relevant_order_ids_sql, sql_engine_prod)
    mask = relevant_ids.end_date_time > datetime(2022, 12, 31)
    relevant_ids_set = {order_release_id for order_release_id in relevant_ids[mask].order_release_id}

    #################################################

    # FIXME: Use prod for go live
    released_stock_tasks_df = pd.read_sql(f'SELECT * FROM ReleasedStockTasksBackup_26092023', sql_engine_prod)
    # released_stock_tasks_df = pd.read_sql(f'SELECT * FROM ReleasedStockTasks', sql_engine_prod)

    product_master_data_df = pd.read_sql(f'SELECT * FROM ProductMasterData', sql_engine_prod)
    # product_master_data_df = pd.read_sql(f'SELECT * FROM ProductMasterData', sql_engine_test)

    released_flow_tasks_df = pd.read_sql(f'SELECT * FROM ReleasedFlowTasksBackup_26092023', sql_engine_prod)
    # released_flow_tasks_df = pd.read_sql(f'SELECT * FROM ReleasedFlowTasks', sql_engine_prod)

    released_non_tasks_df = pd.read_sql(f'SELECT * FROM ReleasedNonTasksBackup_26092023', sql_engine_prod)
    # released_non_tasks_df = pd.read_sql(f'SELECT * FROM ReleasedNonTasks', sql_engine_prod)

    resource_master_data_df = pd.read_sql(f'SELECT * FROM ResourceMasterData', sql_engine_prod)
    # resource_master_data_df = pd.read_sql(f'SELECT * FROM ResourceMasterData', sql_engine_test)

    #################################################
    active_product_id_list = {product_id for product_id in product_master_data_df.product_id}

    flow_task_product_id_df = released_flow_tasks_df[['product_id', 'order_release_id']].drop_duplicates()
    flow_task_product_id_df['product_is_active'] = flow_task_product_id_df.product_id.isin(active_product_id_list)

    non_active_order_release_ids = {row.order_release_id for idx, row in flow_task_product_id_df.iterrows() if
                                    not row.product_is_active}
    discarded_order_ids = released_flow_tasks_df[
        released_flow_tasks_df.order_release_id.isin(non_active_order_release_ids)].order_id.unique()

    for order_release_id in non_active_order_release_ids:
        relevant_ids_set.discard(order_release_id)

        ################################################

    released_flow_tasks_df["exclude_from_process_order_creation"] = False
    released_flow_tasks_df.ignored_validations = [val.replace('check_', '') for val in
                                                  released_flow_tasks_df.ignored_validations]

    depreciated_main_products_df = \
        released_flow_tasks_df.merge(main_product_mapping[main_product_mapping.main_product_new.isna()],
                                     how='inner',
                                     on=['product_id', 'main_product']
                                     )[['order_release_id', 'order_id']].drop_duplicates()

    released_flow_tasks_df = released_flow_tasks_df.merge(
        main_product_mapping[~main_product_mapping.main_product_new.isna()],
        how='left',
        on=['product_id', 'main_product'])

    released_flow_tasks_df.main_product_new = released_flow_tasks_df.main_product_new.fillna(
        released_flow_tasks_df.main_product)
    released_flow_tasks_df.main_product = released_flow_tasks_df.main_product_new
    released_flow_tasks_df.drop('main_product_new', axis=1, inplace=True)

    depreciated_main_products = {row.order_release_id for idx, row in depreciated_main_products_df.iterrows()}
    discarded_order_ids_df = pd.concat([pd.DataFrame(discarded_order_ids, columns=['order_id']),
                                        pd.DataFrame(depreciated_main_products_df.order_id, columns=['order_id'])])

    pd.DataFrame(discarded_order_ids_df.sort_values('order_id')).to_csv(desktop.joinpath('discarded_order_ids.csv'))

    for order_release_id in depreciated_main_products:
        relevant_ids_set.discard(order_release_id)

    flow_task_mask = released_flow_tasks_df.order_release_id.isin(relevant_ids_set)

    # FIXME: Use prod for go live
    released_flow_tasks_df[flow_task_mask].to_sql(
        name='ReleasedFlowTasks',
        # name='ReleasedFlowTasksTest',
        con=sql_engine_prod,
        # con=sql_engine_test,
        if_exists='append',
        index=False)

    ##################################################

    mask = released_non_tasks_df.end_date_time > datetime(2022, 12, 31)

    resource_list = {resource_id for resource_id in resource_master_data_df.resource_id}

    released_non_tasks_df.resource_id = released_non_tasks_df.resource_id.replace({'4980': 'ION4980',
                                                                                   'RO4200': 'NFRO4200'}
                                                                                  )
    active_resources = released_non_tasks_df.resource_id.isin(resource_list)
    bad_resources = released_non_tasks_df[~active_resources]

    released_non_tasks_df[mask].to_sql(
        # name='ReleasedNonTasksTest',
        name='ReleasedNonTasks',
        con=sql_engine_prod,
        # con=sql_engine_test,
        if_exists='append',
        index=False)

    #################################################

    released_stock_tasks_df['fill_split_type'] = 1
    released_stock_tasks_df['drain_split_type'] = 1
    released_stock_tasks_df['fill_to_max'] = 0

    released_stock_tasks_df.ignored_validations = [val.replace('check_', '') for val in
                                                   released_stock_tasks_df.ignored_validations]

    released_stock_tasks_df = released_stock_tasks_df.merge(main_product_mapping, how='left',
                                                            on=['product_id', 'main_product'])
    released_stock_tasks_df.main_product_new = released_stock_tasks_df.main_product_new.fillna(
        released_stock_tasks_df.main_product)
    released_stock_tasks_df.main_product = released_stock_tasks_df.main_product_new
    released_stock_tasks_df.drop('main_product_new', axis=1, inplace=True)

    stock_task_mask = released_stock_tasks_df.order_release_id.isin(relevant_ids_set)

    # FIXME: Use prod for go live
    released_stock_tasks_df[stock_task_mask].to_sql(
        name='ReleasedStockTasks',
        # name='ReleasedStockTasksTest',
        con=sql_engine_prod,
        # con=sql_engine_test,
        if_exists='append',
        index=False)

    pass
