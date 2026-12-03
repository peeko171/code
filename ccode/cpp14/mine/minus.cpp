#include <iostream>
using namespace std;

double subtrct(double aa,double bb) {
    double cc = aa - bb;
    return cc;
}

double mult(double aaa,double bbb) {
    double ccc = aaa * bbb;
    return ccc;
}

double divide(double aaaa,double bbbb) {
    double cccc = aaaa / bbbb;
    return cccc;
}

int main() {
    double a,b;
    cin >> a >> b;
    cout << subtrct(a,b) << endl;
    cin >> a >> b;
    cout << mult(a,b) << endl;
    cin >> a >> b;
    cout << divide(a,b) << endl;
}