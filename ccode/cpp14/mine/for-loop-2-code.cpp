#include <iostream>
using namespace std;

int main() {
    int count;
    bool truefalse = false;
    for(cin >> count;truefalse==false;count--) {
        cout << count << endl;
        if(count==0) {
            truefalse = true;
        }
    }
}
