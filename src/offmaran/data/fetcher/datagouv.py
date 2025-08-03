from offmaran.data.db import DBExecutor

base_path = './data/datagouv/'

class DataGouvFetcher(DBExecutor):
    def __init__(self, base_path: str = './data/'):
        self.init_duckdb(database_path=base_path + 'datas.duckdb')
        self.init_schema('datagouv')
        self.add_exec(self.get_bpe)
    
    def get_bpe(self):
        sql="""
        CREATE TABLE IF NOT EXISTS datagouv.bpe AS 
        SELECT * FROM read_parquet('https://www.insee.fr/fr/statistiques/fichier/8217525/BPE24.parquet')
"""
        self.con.execute(sql)
    


