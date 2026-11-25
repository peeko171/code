#include <iostream>
#include <string>
using namespace std;

int add(int a, int b) {
    int c = a + b;
    return c;
}

int main() {
    int aa,bb;
    cout << "input two numbers seperated by spaces (whole numbers)" << endl;
    cin >> aa >> bb;
    cout << add(aa,bb) << endl;
}
