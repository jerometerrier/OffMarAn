import duckdb
from offmaran.data.db import DBExecutor

base_path = './data/datagouv/'

class DataGouvParser(DBExecutor):
    def __init__(self, base_path: str = './data/'):
        self.init_duckdb(database_path=base_path + 'datas.duckdb')
        self.add_exec(self.select_pharmacies)


    def select_pharmacies(self):
        """
        Sélectionne les pharmacies dans la base de données.
        """
        query = """
        CREATE TABLE IF NOT EXISTS datagouv.pharmacies_creusot AS
        SELECT * FROM datagouv.bpe 
        WHERE dep = '71' AND codpos LIKE '712%' AND NOMRS LIKE '%PHARMACIE%'
        """
        self.exec_query(query)