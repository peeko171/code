#include <iostream>
using namespace std;

void spaces(int count) {
    while(count!=0) {
        cout << " ";
        count--;
    }
}

void stars(int count2) {
    while(count2!=0) {
        cout << "*";
        count2--;
    }
}

int main() {
    int in;
    cout << "input how many rows diamond be" << endl;
    cin >> in;
    cout << "diamonds go below here" << endl;
    int spaces1 = in/2;
    int end = spaces1 - 1;
    int stars1 = 1;
    while(spaces1!=0) {
        spaces(spaces1);
        stars(stars1);
        spaces1--;
        stars1 += 2;
        cout << endl;
    }
    while(spaces1!=(end+2)) {
        spaces(spaces1);
        stars(stars1);
        cout << endl;
        spaces1++;
        stars1 -= 2;
    }
}
