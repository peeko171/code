#include <iostream>
#include <string>
using namespace std;

void tr1(int a) {
    for(int count = a;count!=0;count--) {
        for(int longs = count;longs!=0;longs--) {
            cout << "*";
        }
        cout << endl;
    }
}

void
int main() {
    int tri1;
    cin >> tri1;
    tr1(tri1);
}