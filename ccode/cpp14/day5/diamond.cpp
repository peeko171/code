#include <iostream>
#include <string>
using namespace std;

int main() {
    int count;
    cin >> count;
    int a = count/2;
    int b = count/2;
    int c = a;
    int d = 1;
    while(a!=(a+1)) {
        while(c!=-1) {
            cout << " ";
            c--;
        }
        
        while(d!=a) {
            cout << "*";
            d++;
        }
        cout << endl;
        d++;
    }
}