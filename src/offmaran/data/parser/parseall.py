from datagouv import DataGouvParser
from tqdm.auto import tqdm


if __name__ == "__main__":
    # Exemple d'utilisation pour télécharger le BPE
    datagouv = DataGouvParser()
    datagouv.exec_all()
