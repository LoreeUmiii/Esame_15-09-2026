import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        # 1. punto
        #self._lista_aereoporti = []
        self._lista_stati = []
        self._dict_ariports = {}
        self._graph = nx.DiGraph()

    def get_airports(self):
        lista_aereoporti = DAO.get_all_airports()
        for airport in lista_aereoporti:
            self._dict_ariports[airport.STATE] = airport

        # return self._dict_ariports

    def build_graph(self, min_voli):
        self._lista_stati = DAO.get_states_by_min_voli(min_voli)
        self._graph.add_nodes_from(self._lista_stati)

        archi = DAO.get_edges()
        for arco in archi:
            if arco.stato_1 in self._graph and arco.stato_2 in self._graph:
                self._graph.add_edge(arco.stato_1, arco.stato_2, weigth=arco.peso)

        return self._graph

    def get_stati_raggiungibili(self, starter_state):
        result = []
        vicini = self._graph.successors(starter_state)
        for vicino in vicini:
            #print(f"{vicino} - {self._graph[starter_state][vicino]["weigth"]}")
            result.append((vicino, self._graph[starter_state][vicino]["weigth"]))
        result.sort(key=lambda x: x[1], reverse=True)
        return result