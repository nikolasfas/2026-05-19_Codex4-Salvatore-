from model.model import Model

myModel = Model()
myModel.buildGraph(1, 5)
nodes, edges = myModel.getGraphDetails()
print(f"Nodi: {len(nodes)}, Archi: {len(edges)}")

heavyEdges = myModel.getHeavyEdges()
for u, v, data in heavyEdges:
    print(f"{u} --> {v}: {data['weight']}")

maxCompatible = myModel.getMaxIncidence()
print(f"{maxCompatible[0]}: {maxCompatible[1]}")

numCompConn, lunghMAx, maxCompConn = myModel.getCompConn()
print(f"Numero di componenti connesse: {numCompConn}")
print(f"Dimensione componente più grande: {lunghMAx}")
for node in maxCompConn:
    print(f"{node[0]}: {node[1]}")

bestPath, bestValue = myModel.handleGraph(128, 4)
print(f"Peso totale cammino: {bestValue}")
for node in bestPath:
    print(f"{node} - popolarità: {len(node.Tracks)}")

for i in range(len(bestPath)-1):
    n1 = bestPath[i]
    n2 = bestPath[i+1]
    score = myModel.getScore(n1, n2)
    print(f"{n1} --> {n2}: {score}")
