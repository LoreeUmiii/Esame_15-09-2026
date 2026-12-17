from database.DB_connect import DBConnect
from model.airport import Airport
from model.connessioni import Connessioni


class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_states_by_min_voli(min_voli):
        result =  []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query =  """select a1.state, count(f.id) as num_voli
                        from airports a1, flights f, airports a2 
                        where f.ORIGIN_AIRPORT_ID = a1.id and f.DESTINATION_AIRPORT_ID = a2.id 
                        and f.ORIGIN_AIRPORT_ID <> f.DESTINATION_AIRPORT_ID 
                        group by a1.state
                        having num_voli >= %s
                        order by a1.state"""
            cursor.execute(query, (min_voli,))
            for row in cursor:
                result.append(row["state"])

        except Exception as e:
            print(f"Errore nell'esecuzione della query: {e}")
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_edges():
        result = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query =  """select a1.state as stato1, a2.state as stato2, count(f.id) as num_voli
                        from airports a1, flights f, airports a2 
                        where f.ORIGIN_AIRPORT_ID = a1.id and f.DESTINATION_AIRPORT_ID = a2.id 
                        and f.ORIGIN_AIRPORT_ID <> f.DESTINATION_AIRPORT_ID and a1.state <> a2.state
                        group by a1.state,a2.state"""
            cursor.execute(query)
            for row in cursor:
                result.append(Connessioni(row["stato1"], row["stato2"], row["num_voli"]))

        except Exception as e:
            print(f"Errore nell'esecuzione della query: {e}")
        finally:
            cursor.close()
            cnx.close()

        return result
















