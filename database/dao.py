from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        cursor = None
        try:
            cursor = cnx.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, codice, nome, citta, provincia, latitudine, longitudine "
                "FROM filiale ORDER BY id"
            )
            filiali = [
                Filiale(
                    riga["id"],
                    riga["codice"],
                    riga["nome"],
                    riga["citta"],
                    riga["provincia"],
                    riga["latitudine"],
                    riga["longitudine"],
                )
                for riga in cursor
            ]
            return filiali
        except Exception as err:
            print(f"Errore in DAO.get_filiali: {err}")
            return None
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if cnx is not None:
                try:
                    if cnx.is_connected():
                        cnx.close()
                except Exception:
                    pass

    @staticmethod
    def get_collegamenti():
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        cursor = None
        try:
            cursor = cnx.cursor(dictionary=True)
            cursor.execute(
                "SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_1, "
                "GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_filiale_2, "
                "SUM(importo) AS totale, COUNT(importo) AS num_bonifici "
                "FROM bonifico "
                "WHERE id_filiale_origine <> id_filiale_destinazione "
                "GROUP BY id_filiale_1, id_filiale_2 "
                "ORDER BY id_filiale_1, id_filiale_2"
            )
            collegamenti = [
                {
                    "id_filiale_1": riga["id_filiale_1"],
                    "id_filiale_2": riga["id_filiale_2"],
                    "totale": float(riga["totale"]),
                    "num_bonifici": riga["num_bonifici"],
                }
                for riga in cursor
            ]
            return collegamenti
        except Exception as err:
            print(f"Errore in DAO.get_collegamenti: {err}")
            return None
        finally:
            if cursor is not None:
                try:
                    cursor.close()
                except Exception:
                    pass
            if cnx is not None:
                try:
                    if cnx.is_connected():
                        cnx.close()
                except Exception:
                    pass