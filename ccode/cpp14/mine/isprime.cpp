#include <iostream>
using namespace std;

bool isprime(int a) {
    int count = a;
    int primes = 0;
    while(count!=0) {
        if(a%2==0) {
            primes++;
        }
        count--;
    }
    cout << primes;
    if(primes==2) {
        return true;
    } else {
        return false;
    }
}

int main() {
    int in;
    cin >> in;
    if(isprime(in)==true) {
        cout << "prime";
    } else {
        cout << "not prime";
    }
    cout << endl;
}