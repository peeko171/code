#include <iostream>
#include <cmath>
using namespace std;

int main() {
    int a,b;
    a = 1;
    while(a<1000) {
        b = 1;
        while(b<1000) {
            if((pow(a,3) + 2 * a * b) == 2013) {
                cout << a << " " << b << endl;
            }
            b++;
        }
        a++;
    }
}