#include <iostream>
using namespace std;

int main() {
    int count;
    int sum = 0;
    cout << "input number: " << endl;
    for(cin >> count;count!=0;count--) {
        sum += count;
    }
    cout << "sum: " << sum << endl;
}