import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from tool.backend import get_odbc_driver

if __name__ == '__main__':
    """

    DROP TABLE ResourceViews
    DROP TABLE ProductSequence
    DROP TABLE ResourceConnections
    DROP TABLE ReleasedStockTasks
    DROP TABLE ReleasedFlowTasks
    DROP TABLE ReleasedNonTasks
    DROP TABLE ResourceCapacity
	DROP TABLE ReleasedBatchJobTasks
    DROP TABLE BOMList
    DROP TABLE ReleaseIDs
    DROP TABLE TablePrettyNames
	DROP TABLE ValidStorageProductCombinations
	DROP TABLE ProductMasterData
	DROP TABLE ResourceMasterData
	DROP TABLE ColorCodes
	DROP TABLE ProcessStepTypes



    """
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

    process_step_types = pd.read_sql(f'SELECT step_name, view_rank FROM ProcessStepTypes ORDER BY step_id',
                                     sql_engine_prod)

    process_step_types.to_sql(name="ProcessStepTypes",
                              con=sql_engine_test,
                              if_exists='append',
                              index=False)

    release_ids = pd.read_sql(f'SELECT release_user FROM ReleaseIDs',
                              sql_engine_prod)

    release_ids.to_sql(name="ReleaseIDs",
                       con=sql_engine_test,
                       if_exists='append',
                       index=False)

    tables = ['ColorCodes',
              'ResourceMasterData',
              'ProductMasterData',
              'BOMList',
              'ResourceCapacity',
              'ResourceConnections',
              'ProductSequence',
              'ResourceViews',
              'TablePrettyNames',
              'ValidStorageProductCombinations',
              ]

    for table in tables:
        prod_df = pd.read_sql(f'SELECT * FROM {table}', sql_engine_prod)

        prod_df.to_sql(name=table,
                       con=sql_engine_test,
                       if_exists='append',
                       index=False)

    release_tables = ['ReleasedStockTasks', 'ReleasedNonTasks', 'ReleasedFlowTasks', 'ReleasedBatchJobTasks']

    for table in release_tables:
        prod_df = pd.read_sql(f'SELECT * FROM {table}', sql_engine_prod)

        prod_df.to_sql(name=table,
                       con=sql_engine_test,
                       if_exists='append',
                       index=False)

    # df = pd.read_sql(f'SELECT * FROM ReleasedFlowTasks_20231011',
    #                  sql_engine_prod)
    #
    # df.to_sql(name="ReleasedFlowTasks",
    #           con=sql_engine_test,
    #           if_exists='append',
    #           index=False)
    #
    #
    # df = pd.read_sql(f'SELECT * FROM ReleasedStockTasks_20231011',
    #                  sql_engine_prod)
    #
    # df.to_sql(name="ReleasedStockTasks",
    #           con=sql_engine_test,
    #           if_exists='append',
    #           index=False)
    #
    #
    #
    # df = pd.read_sql(f'SELECT * FROM ReleasedBatchJobTasks_20231011 ',
    #                  sql_engine_prod)
    #
    # df.to_sql(name="ReleasedBatchJobTasks",
    #           con=sql_engine_test,
    #           if_exists='append',
    #           index=False)
    #


    pass
