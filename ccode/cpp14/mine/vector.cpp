#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<int> vec;
    int in,in1;
    cin >> in;
    while(in!=0) {
        cin >> in1;
        vec.push_back(in1);
        in--;
    }
    sort(vec.begin(),vec.end());
    int sizes = vec.size();
    int pos = 0;
    while(sizes!=0) {
        cout << vec[pos] << " ";
        pos++;
        sizes--;
    }
}