import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        # TODO

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()

        nodi = DAO.get_magazzini(year)
        archi = DAO.get_rotte(year)

        self.G.add_nodes_from(nodi.values())

        for tratta in archi:
            u = nodi[tratta.id_A]
            v = nodi[tratta.id_B]
            self.G.add_edge(u, v, weight=tratta.peso)
        # TODO

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi = [peso for u, v, peso in self.G.edges(data="weight")]
        return min(pesi, default=None), max(pesi, default=None)

        # TODO

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0
        for u, v, peso in self.G.edges(data="weight"):
            if peso < soglia:
                minori += 1
            elif peso > soglia:
                maggiori += 1
        return minori, maggiori

        # TODO

    """Implementare la parte di ricerca del cammino minimo"""

    def get_cammino_minimo_nx(self, soglia):
        archi_validi = [(u, v) for u, v, peso in self.G.edges(data="weight") if peso > soglia]
        grafo_filtrato = self.G.edge_subgraph(archi_validi)

        # variabili utili
        # con float("inf") il primo trio valido diventa automaticamente il migliore
        peso_migliore = float("inf")
        cammino_migliore = []

        # per formare un cammino, il magazzino centrale deve avere almeno due vicini distinti
        for centro in grafo_filtrato:
            vicini = list(grafo_filtrato.neighbors(centro))
            if len(vicini) < 2:
                continue

            # ordino i vicini per peso dell'arco e scelgo i due più economici.
            vicini.sort(key=lambda v: grafo_filtrato[centro][v]["weight"])
            primo, secondo = vicini[:2]

            # peso trio
            peso_totale = (grafo_filtrato[centro][primo]["weight"]
                           + grafo_filtrato[centro][secondo]["weight"])

            # verifica
            if peso_totale < peso_migliore:
                peso_migliore = peso_totale
                cammino_migliore = [primo, centro, secondo]

        return cammino_migliore

        # ora con la ricorsione

    def get_cammino_minimo_ricorsivo(self, soglia):
        # a ogni nuova ricerca riparto senza una soluzione.
        # con peso infinito, il primo cammino valido diventa il migliore.
        self._cammino_migliore = []
        self._peso_migliore = float("inf")

        # ogni magazzino può essere la partenza. Con un solo nodo il peso è 0.
        for partenza in self.G:
            self._cerca_cammino([partenza], 0, soglia)

        return self._cammino_migliore

    def _cerca_cammino(self, cammino, peso_attuale, soglia):
        # caso base: ho due archi. Proseguire aumenterebbe il peso.
        if len(cammino) == 3:
            if peso_attuale < self._peso_migliore:
                self._peso_migliore = peso_attuale
                # salvo una copia perché i pop successivi modificheranno cammino.
                self._cammino_migliore = cammino.copy()
            return

        # posso proseguire solo dai vicini dell'ultimo magazzino raggiunto.
        ultimo = cammino[-1]
        for vicino in self.G.neighbors(ultimo):
            peso_arco = self.G[ultimo][vicino]["weight"]

            # la rotta deve superare la soglia e portare a un magazzino nuovo per questo cammino.
            if peso_arco > soglia and vicino not in cammino:
                cammino.append(vicino)
                self._cerca_cammino(cammino, peso_attuale + peso_arco, soglia)
                # backtracking: tolgo il vicino appena provato per poter provare il successivo.
                cammino.pop()


    # TODO
