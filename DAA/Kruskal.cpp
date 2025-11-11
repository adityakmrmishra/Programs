#include <iostream>
#include <algorithm>
using namespace std;

typedef struct edge
{
    int u, v, weight;
} edge;

void applyUnion(int belongs[], int n, int v1, int v2)
{
    for (int i = 0; i < n; i++)
    {
        if (belongs[i] == v2)
            belongs[i] = v1;
    }
}

bool compareWeights(edge a, edge b)
{
    return a.weight < b.weight;
}

void kruskalalgo(int n, edge edgeList[], int &e, edge spanList[], int &s)
{
    sort(edgeList, edgeList + e, compareWeights);
    int belongs[n];
    for (int i = 0; i < n; i++)
        belongs[i] = i;
    int v1, v2;
    for (int i = 0; i < e; i++)
    {
        v1 = belongs[edgeList[i].u];
        v2 = belongs[edgeList[i].v];
        if (v1 != v2)
        {
            spanList[s] = edgeList[i];
            s++;
            applyUnion(belongs, n, v1, v2);
        }
    }
}

int main()
{

    int n, e = 0, s = 0;
    system("cls");
    cout << "Enter number of vertices: ";
    cin >> n;
    cout << "Enter number of edges: ";
    cin >> e;
    edge edgeList[e], spanList[e];
    cout << "Enter weight of edge between the vertices:\n";
    for (int i = 0; i < e; i++)
    {
        cout << "\nu: ";
        cin >> edgeList[i].u;
        cout << "v: ";
        cin >> edgeList[i].v;
        cout << "w: ";
        cin >> edgeList[i].weight;
    }
    kruskalalgo(n, edgeList, e, spanList, s);
    cout << "\nSpanning tree for graph: ";
    for (int i = 0; i < s; i++)
        cout << "\n(" << spanList[i].u << ", " << spanList[i].v << "): " << spanList[i].weight;
    return 0;
}