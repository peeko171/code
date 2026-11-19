#include <iostream>
#include <vector>
#include <string>
using namespace std;

int main() {
    int count;
    vector<string> vec;
    cin >> count;
    string in;
    while(count!=0) {
        cin >> in;
        vec.push_back(in);
        count--;
    }
    int sizes = vec.size() - 1;
    int pos;
    while(sizes!=-1) {
        pos = vec[sizes].length() - 1;
        while(pos!=-1) {
            cout << vec[sizes][pos];
            pos--;
        }
        sizes--;
    cout << " ";
    }
}
