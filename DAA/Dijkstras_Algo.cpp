#include <iostream>
using namespace std;

typedef struct edge
{
    int u, v, weight;
} edge;

typedef struct PrimsTable
{
    int key, pie, spt;
} PrimsTable;

void path(PrimsTable table[], int source, int destination)
{
    if(destination == source)
    {
        cout << source;
        return;
    }
    path(table, source, table[destination].pie);
    cout << " --> "<< destination;
}

void DijkstrasAlgo(int n, edge edgeList[], int e, int source, PrimsTable table[])
{
    for (int i = 0; i < n; i++)
    {
        table[i].key = INT_MAX;
        table[i].spt = false;
    }
    table[source].key = 0;
    table[source].pie = -1;

    for (int i = 0; i < n; i++)
    {
        int min = INT_MAX, minPos;
        for (int i = 0; i < n; i++)
        {
            if (table[i].spt == false && table[i].key < min)
            {
                min = table[i].key;
                minPos = i;
            }
        }
        table[minPos].spt = true;
        if (table[minPos].pie == -1)
            cout << "\nAll shortest paths from " << source << " are: ";
        else
        {
            cout << endl;
            path(table, source, minPos);   
            cout << " = " << table[minPos].key;
        }
        for (int i = 0; i < e; i++)
        {
            if (edgeList[i].u == minPos)
            {
                int neighbour = edgeList[i].v;
                if (table[neighbour].spt == false && 
                    table[neighbour].key > table[minPos].key + edgeList[i].weight)
                {
                    table[neighbour].key = table[minPos].key + edgeList[i].weight;
                    table[neighbour].pie = edgeList[i].u;
                }
            }
        }
    }
}

int main()
{
    int n, e = 0, source;
    system("cls");
    cout << "Enter number of vertices: ";
    cin >> n;
    cout << "Enter number of edges: ";
    cin >> e;
    cout << "Enter vertice number of source (0 - " << n << "): ";
    cin >> source;
    edge edgeList[e];
    cout << "Enter vertice no.(starting from 0) of two neighbouring vertices " 
         << "in the order of direction of edge between them "
         << "and the weight of the edge between them:\n";
    for (int i = 0; i < e; i++)
    {
        cout << "\nVertice 1: ";
        cin >> edgeList[i].u;
        cout << "Vertice 2: ";
        cin >> edgeList[i].v;
        cout << "Weight of edge: ";
        cin >> edgeList[i].weight;
    }
    PrimsTable table[n];
    DijkstrasAlgo(n, edgeList, e, source, table);
    return 0;
}
