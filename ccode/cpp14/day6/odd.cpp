#include <iostream>
using namespace std;

int main() {
    int out = 1;
    for(int count = 100;count>out;out++) {
        if((out % 2)!=0) {
            cout << out << endl;
        }
    }
}