import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename = "logs/ingestion_db.log",
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    filemode = "a"
)

engine = create_engine('postgresql+psycopg2://postgres:rafi@localhost:5432/inventory_db')

def ingest_db(df, table_name, engine):
    '''Data Ingestion from Dataframe to Database table'''
    first_chunk = True
    for chunk in pd.read_csv(df, chunksize=100000):
        if first_chunk:
            chunk.to_sql(table_name, con=engine, if_exists='replace', index=False)
            first_chunk = False
        else:
            chunk.to_sql(table_name, con=engine, if_exists='append', index=False)

def load_raw_data():
    '''Load the CSV data to the Dataframe and Ingest into DB'''
    start = time.time()
    for file in os.listdir('data'):
        if '.csv' in file:
            df = os.path.join('data', file)
            logging.info(f'Ingesting {file} in db')
            ingest_db(df, file[:-4], engine)
    end = time.time()
    total_time = (end-start)/60
    logging.info('-----------Ingestion Complete-----------')
    logging.info(f'total time taken {total_time} minutes')
    
if __name__ == '__main__':
    load_raw_data()
    