import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._artists = []
        self._graph = nx.Graph()
        self._idMapA = {}

    def getScore(self, n1, n2):
        return self._graph[n1][n2]['weight']


    def handleGraph(self, ArtistId, L):

        start  = self._idMapA[ArtistId]
        parziale = [start]

        self._bestPath = []
        self._bestValue = 0

        self._ricorsione(parziale, L, 0, 0)

        return self._bestPath, self._bestValue


    def _ricorsione(self, parziale, L, currentValue, totValue):

        if len(parziale) == L+1:
            if totValue > self._bestValue:
                self._bestValue = totValue
                self._bestPath  = copy.deepcopy(parziale)

        if len(parziale) < L+1:

            for node in self._graph.neighbors(parziale[-1]):
                if node not in parziale:

                    newValue = len(node.Tracks)
                    if newValue > currentValue:

                        nuovoPeso = self._graph[parziale[-1]][node]['weight']
                        parziale.append(node)
                        self._ricorsione(parziale, L, newValue, totValue+nuovoPeso)
                        parziale.pop()


    def getAllGenres(self):
        genres = DAO.getAllGenre()
        return genres

    def getCompConn(self):

        compConn = list(nx.connected_components(self._graph))
        numCompConn = len(compConn)

        maxCompConn = list(max(compConn, key=len))

        archiIncidenti = []

        for node in maxCompConn:
            weightIncidence = 0

            for u, v, data in self._graph.edges(node, data=True):
                weightIncidence += data["weight"]

            archiIncidenti.append((node, weightIncidence))

        archiIncidenti.sort(key=lambda x: x[1], reverse=True)

        bestFive = archiIncidenti[:5]

        return numCompConn, len(maxCompConn), bestFive

    def getMaxIncidence(self):
        archiIncidenti = []

        for node in self._graph.nodes:
            weightIncidence = 0
            for u, v, data in self._graph.edges(node, data=True):
                weightIncidence += data['weight']

            archiIncidenti.append((node, weightIncidence))

        return max(archiIncidenti, key= lambda x: x[1])

    def getHeavyEdges(self):

        edges = list(self._graph.edges(data=True))
        edges.sort(key=lambda x: x[2]['weight'], reverse =True)

        return edges[:5]

    def getGraphDetails(self):
        nodes = self._graph.nodes
        edges = self._graph.edges
        return nodes, edges

    def buildGraph(self, GenreId, K):

        self._artists = DAO.getAllArtists(GenreId, K)
        for artist in self._artists:
            self._idMapA[artist.ArtistId] = artist

        self._graph.add_nodes_from(self._artists)

        for artist in self._artists:
            customerArtist = DAO.getClinets4Artist(GenreId, artist.ArtistId)
            playlistArstit = DAO.getPlaylists4Artist(GenreId, artist.ArtistId)
            tracksArtist = DAO.getTracks4Artist(GenreId, artist.ArtistId)

            artist.Customers.update(customerArtist)
            artist.Playlists.update(playlistArstit)
            artist.Tracks.update(tracksArtist)

        nodes = list(self._graph.nodes)
        for i in range(len(nodes)):
            n1 = nodes[i]
            n1Customers = n1.Customers
            n1Playlists = n1.Playlists

            for j in range(i+1, len(nodes)):
                n2 = nodes[j]
                n2Customers = n2.Customers
                n2Playlists = n2.Playlists

                commonC = n1Customers & n2Customers
                commonP = n1Playlists & n2Playlists

                if len(commonC) >= 1:
                    self._graph.add_edge(n1, n2, weight= len(commonC)+len(commonP))
