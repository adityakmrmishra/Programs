#include <iostream>
#include <stack>
using namespace std;

typedef struct item
{
    int weight, value;
} item;

int zero_one_knapsack(int items, int capacity, item itemInfo[], int **knapsack)
{
    for (int i = 0; i <= items; i++)
        knapsack[i][0] = 0;
    for (int i = 0; i <= capacity; i++)
        knapsack[0][i] = 0;
    for (int i = 1; i <= items; i++)
    {
        for (int j = 1; j <= capacity; j++)
        {   
            if(itemInfo[i].weight > j)
                knapsack[i][j] = knapsack[i - 1][j];
            else if (knapsack[i - 1][j] > 
                ((knapsack[i - 1][j - (itemInfo[i].weight)]) + itemInfo[i].value))
                knapsack[i][j] = knapsack[i - 1][j];
            else
                knapsack[i][j] = 
                (knapsack[i - 1][j - (itemInfo[i].weight)]) + itemInfo[i].value;
        }
    }

    stack<int> s; 
    cout << "\nItems included: ";
    int i = items, j = capacity;
    while(i != 0)
    {
        if(knapsack[i - 1][j] != knapsack[i][j])
        {
            s.push(i);
            j = j - itemInfo[i].weight;
        }
        i = i - 1;
    }
    while(!s.empty())
    {
        cout << s.top() << " ";
        s.pop();
    }
    return knapsack[items][capacity];
}

int main()
{
    system("cls");
    int items, capacity;
    cout << "Enter number of items: ";
    cin >> items;
    cout << "Enter capacity: ";
    cin >> capacity;
    item itemInfo[items + 1];
    cout << "Enter weight and value for each item:\n";
    for (int i = 1; i <= items; i++)
    {
        cout << "\nItem " << i << ":" << endl;
        cin >> itemInfo[i].weight;
        cin >> itemInfo[i].value;
    }
    int **knapsack = new int *[items + 1];
    for (int i = 0; i <= items; i++)
        knapsack[i] = new int[capacity + 1];
    int maxValue = zero_one_knapsack(items, capacity, itemInfo, knapsack);
    cout << "\nMax value = " << maxValue; 

    return 0;
}