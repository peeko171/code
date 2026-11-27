#include <iostream>
using namespace std;

bool findPrime(int x, int prime = 0) {
    for(int count = x;count!=0;count--) {
        if(x % count == 0) {
            prime++;
        }
    }
    if(prime==2) {
        return true;
    } else {
        return false;
    }
}

int main() {
    cout << "input number to check for primes under: ";
    int count2;
    for(cin >> count2;count2!=0;count2--) {
        if(findPrime(count2)==true) {
            cout << count2 << " ";
        }
    }
    cout << endl;
}
