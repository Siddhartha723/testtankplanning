import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from tool.backend import get_odbc_driver

if __name__ == '__main__':
    load_dotenv()
    uid_test = os.getenv("USER_TEST")
    pwd_test = os.getenv("PWD_TEST")

    uid_prod = os.getenv("USER_PROD")
    pwd_prod = os.getenv("PWD_PROD")

    odbc_string_test = f'Driver=$sql_driver$;Server=tcp:az-ps-pr-sql-001.database.windows.net;Encrypt=Yes;Database=AZ-SD-TS-TankPlanning;UID={uid_test};PWD={pwd_test};'

    odbc_string_test = odbc_string_test.replace('$sql_driver$', get_odbc_driver())

    test_url = URL.create(drivername="mssql+pyodbc", query={'odbc_connect': odbc_string_test})

    sql_engine_test = create_engine(test_url, fast_executemany=True)

    tables = [
        'ResourceMasterData',
        'ProductMasterData',
        'BOMList',
        'ResourceCapacity',
        'ResourceConnections',
        'ProductSequence',
        'ResourceViews']

    desktop = Path('C:\\Users\\LAD_EXT_CASCH\\Desktop')
    excel_path = desktop.joinpath('MasterData 13072023 DP v2.xlsx')

    bom_list_df = pd.read_excel(excel_path, sheet_name='BOMList', dtype={'product_id': str, 'child': str})
    resource_master_data_df = pd.read_excel(excel_path, sheet_name='ResourceMasterData')
    resource_capacity_df = pd.read_excel(excel_path, sheet_name='ResourceCapacity',
                                         dtype={'product_id': str, 'sap_production_version': str,
                                                'sap_operation_number': str})
    product_master_data_df = pd.read_excel(excel_path, sheet_name='ProductMasterData',
                                           dtype={'product_id': str, 'storage_step': pd.Int64Dtype()})
    resource_view_df = pd.read_excel(excel_path, sheet_name='Resource View')
    resource_connection_df = pd.read_excel(excel_path, sheet_name='ResourceConection')
    names_df = pd.read_excel(excel_path, sheet_name='Names')
    # process_step_types_df = pd.read_excel(excel_path, sheet_name='Sheet1').sort_values('step_id')[['step_name', 'view_rank']]

    bom_list_df.to_sql(name="BOMList1",
                       con=sql_engine_test,
                       if_exists='append',
                       index=False)

    resource_master_data_df.to_sql(name="ResourceMasterData1",
                                   con=sql_engine_test,
                                   if_exists='append',
                                   index=False)

    resource_capacity_df.to_sql(name="ResourceCapacity1",
                                con=sql_engine_test,
                                if_exists='append',
                                index=False)

    product_master_data_df.to_sql(name="ProductMasterData1",
                                  con=sql_engine_test,
                                  if_exists='append',
                                  index=False)

    resource_view_df.to_sql(name="ResourceViews1",
                            con=sql_engine_test,
                            if_exists='append',
                            index=False)

    resource_connection_df.to_sql(name="ResourceConnections1",
                                  con=sql_engine_test,
                                  if_exists='append',
                                  index=False)

    # process_step_types_df.to_sql(name="ProcessStepTypes1",
    #                                    con=sql_engine_test,
    #                                    if_exists='append',
    #                                    index=False)

    names_df.to_sql(name="TablePrettyNames",
                    con=sql_engine_test,
                    if_exists='append',
                    index=False)

    pass


"""

DELETE FROM BOMList1
DELETE FROM ProductMasterData1
DELETE FROM ResourceCapacity1
DELETE FROM ResourceViews1
DELETE FROM ResourceConnections1
DELETE FROM ResourceMasterData1
DELETE FROM TablePrettyNames



DELETE FROM BOMList
DELETE FROM ProductMasterDatas
DELETE FROM ResourceCapacity
DELETE FROM ResourceViews
DELETE FROM ResourceConnections
DELETE FROM ResourceMasterData

"""