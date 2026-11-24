#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int count;
    cin >> count;
    int in;
    vector<int> vec;
    while(count!=0) {
        cin >> in;
        vec.push_back(in);
        count--;
    }
    sort(vec.begin(),vec.end());
    int sizes = vec.size();
    int pos = 0;
    while(sizes!=0) {
        cout << vec[pos] << endl;
        pos++;
        sizes--;
    }
}
