from datagouv import DataGouvFetcher
from tqdm.auto import tqdm


if __name__ == "__main__":
    # Exemple d'utilisation pour télécharger le BPE
    datagouv = DataGouvFetcher()
    datagouv.exec_all()
