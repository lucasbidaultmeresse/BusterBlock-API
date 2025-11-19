import os
import pytest
from pathlib import Path
from dotenv import load_dotenv
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from unittest.mock import MagicMock

@pytest.fixture(scope="session")
def configurer_bd_test():
    chemin_dotenv = Path(__file__).resolve().parent.parent / ".env.test"
    load_dotenv(chemin_dotenv)
    return {
        "host": os.getenv("MARIADB_HOST"),
        "user": os.getenv("MARIADB_USER"),
        "password": os.getenv("MARIADB_PASSWORD"),
        "database": os.getenv("MARIADB_DATABASE_TEST"),
        "port": int(os.getenv("MARIADB_PORT", 3306))
    }

# @pytest.fixture(scope="session")
# def magasin_dao(configurer_bd_test):
#     magasin_dao = MagasinsDAO(configurer_bd_test)
#     # magasin_dao.vider_tables(["magasin", "film"])
#     # pass
#     # Mocker get_connexion:
#     magasin_dao.get_connexion = MagicMock()
#     yield magasin_dao
#     # magasin_dao.vider_tables(["magasin", "film"])
#     # pass
#     # Mocker get_connexion:
#     magasin_dao.get_connexion = MagicMock()

@pytest.fixture()
def magasin_dao(configurer_bd_test):

    dao = MagasinsDAO(configurer_bd_test)

    # Mock connexion MariaDB
    fake_conn = MagicMock()
    fake_cursor = MagicMock()

    # Chaînage normal pour une vraie connexion
    fake_conn.cursor.return_value = fake_cursor
    fake_conn.commit.return_value = None
    fake_conn.close.return_value = None

    # Affecter le faux retour de get_connexion()
    dao.get_connexion = MagicMock(return_value=fake_conn)

    # Permet aux tests de changer le comportement du cursor
    dao._fake_conn = fake_conn
    dao._fake_cursor = fake_cursor

    yield dao

    # Nettoyage
    dao.get_connexion = None