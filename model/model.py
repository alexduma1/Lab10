from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        self._nodes = DAO.get_filiali()
        self._edges = DAO.get_collegamenti()
        if self._nodes is None or self._edges is None:
            return

        filiali_map = {filiale.id: filiale for filiale in self._nodes}
        self.G.add_nodes_from(self._nodes)

        for collegamento in self._edges:
            importo_medio = collegamento["totale"] / collegamento["num_bonifici"]
            if importo_medio >= threshold:
                filiale_1 = filiali_map[collegamento["id_filiale_1"]]
                filiale_2 = filiali_map[collegamento["id_filiale_2"]]
                self.G.add_edge(filiale_1, filiale_2, weight=importo_medio)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
