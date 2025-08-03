from tqdm.auto import tqdm
import duckdb   

class DBExecutor:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(DBExecutor, cls).__new__(cls)
        return cls._instance

    def init_duckdb(self, database_path: str = './data/datagouv/datas.duckdb'):
        """
        Initialise la connexion DuckDB et crée la table si elle n'existe pas.
        """
        init = """
        INSTALL httpfs;
        LOAD httpfs;
        SET force_download=true
        """
        self.con = duckdb.connect(database=database_path, read_only=False)
        self.con.execute(init)
        self.execs = []

    def add_exec(self, exec):
        """
        Ajoute une liste de fetcher à la liste des fetchers.
        """
        if isinstance(exec, list):
            self.execs.extend(exec)
        else:
            if not callable(exec):
                raise TypeError("exec must be a callable or a list of callables")
            if exec not in self.execs:
                print(f"Adding exec: {exec.__name__}")
            self.execs.append(exec)

    def exec_all(self):
        """
        Exécute tous les fetchers ajoutés.
        """
        t = tqdm(self.execs, desc="Fetching data")
        for exec in t:
            t.set_description_str(f"Fetching {exec.__name__}")
            exec()
        self.con.commit()

    def init_schema(self, schema: str):
        """
        Initialise le schéma dans DuckDB.
        """
        sql = f"CREATE SCHEMA IF NOT EXISTS {schema}"
        self.con.execute(sql)
        self.con.commit()

    def exec_query(self, query: str):
        """
        Exécute une requête SQL et retourne le résultat.
        """
        self.con.execute(query)
        self.con.commit()
    
    
    def __del__(self):
        """
        Ferme la connexion DuckDB à la destruction de l'objet.
        """
        if hasattr(self, 'con'):
            self.con.close()

    