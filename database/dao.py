from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_magazzini(year):
        conn = DBConnect.get_connection()

        if conn is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = None

        try:
            cursor = conn.cursor(dictionary=True)

            query = """
                        SELECT m.id, m.nome
                        FROM magazzino m, rotta r
                        WHERE (m.id = r.id_magazzino1 OR m.id = r.id_magazzino2)
    	                    AND r.id_magazzino1 <> r.id_magazzino2
    	                    AND r.anno <= %s
                        GROUP BY m.id, m.nome
                        """

            cursor.execute(query, (year,))

            nodi = {}

            for row in cursor:
                magazzino = Magazzino(**row)

                # La chiave del dizionario è l'ID univoco del nodo.
                nodi[magazzino.id] = magazzino

            return nodi

        finally:
            if cursor is not None:
                cursor.close()
            conn.close()

    @staticmethod
    def get_rotte(year):
        conn = DBConnect.get_connection()

        if conn is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = None

        try:
            cursor = conn.cursor(dictionary=True)

            # Adattare colonne, tabella e filtro alla traccia.
            query = """
                        SELECT r.id_magazzino1 AS id_A,
                            r.id_magazzino2 AS id_B,
                            r.distanza,
                            r.tipo_strada
                        FROM rotta r
                        WHERE r.anno <= %s
                            AND r.id_magazzino1 <> r.id_magazzino2
                        """

            cursor.execute(query, (year,))

            archi = []

            fattori = {"autostrada": 1, "statale": 1.5, "sterrata": 2}

            for row in cursor:
                '''
                p = float(row["distanza"]) * fattori[row["tipo_strada"]]
                rotta = Rotta(id_A=row["id_A"], id_B=row["id_B"], peso=p)
                archi.append(rotta)
                '''
                archi.append(Rotta(id_A=row["id_A"],
                                   id_B=row["id_B"],
                                   peso=float(row["distanza"]) * fattori[row["tipo_strada"]]
                                   )
                             )
            return archi

        finally:
            if cursor is not None:
                cursor.close()
            conn.close()
    # TODO
