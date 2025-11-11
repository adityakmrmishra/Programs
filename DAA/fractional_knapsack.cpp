#include <iostream>
#include<algorithm>

using namespace std;

typedef struct item
{
    int  value, weight;
    
} item;

bool compare(struct item a, struct item b)
{
    double r1 = (double)a.value / (double)a.weight;
    double r2 = (double)b.value / (double)b.weight;
    return r1 > r2;
}
  
// Main greedy function to solve problem
double fractionalKnapsack(int w, item ItemList[], int n)
{
    sort(ItemList , ItemList + n , compare);
   
    int current_w = 0; // Current weight in knapsack
    double finalvalue = 0.0; // Result (value in Knapsack)
  
    for (int i = 0; i < n; i++)
    {
        if (current_w + ItemList[i].weight <= w)
        {
            current_w += ItemList[i].weight;
            finalvalue += ItemList[i].value;
        }
  
        else 
        {
            int remain = w - current_w;
            finalvalue += ItemList[i].value  * (double)(remain / (double)ItemList[i].weight);
            break;
        }
    }
    return finalvalue;
}

int main()
{
    int n,w;
    system("cls");
    cout << "Enter number of items: ";
    cin >> n;
    cout << "Enter the value and weight of the items:\n";
    item ItemList[n];
    for (int i = 0; i < n; i++)
    {
        cout << "\nenter value: ";
        cin >> ItemList[i].value;
        cout << "enter weight: ";
        cin >> ItemList[i].weight;
    }
    cout << "enter the capacity of knapsack: ";
    cin >>w;
    cout << "Maximum value we can obtain = "<< fractionalKnapsack(w, ItemList,n);
    return 0;
}    