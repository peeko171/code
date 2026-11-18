#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
vector<int> sorts;
int num,count;
cin >> count;
while(count!=0) {
cin >> num;
sorts.push_back(num);
count--;
}
int vectorpos;
vectorpos=0;
sort(sorts.begin(),sorts.end());
while(vectorpos!=(sorts.size())) {
cout << sorts[vectorpos] << endl;
vectorpos++;
}
}

