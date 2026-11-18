#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
int a,b,c,d;
vector<int> height;
int input;
int count;
cin >> count;
while(count!=0) {
cin >> input;
height.push_back(input);
count--;
}
sort(height.begin(),height.end());
a = height.front();
b = height.back();
cout << a << endl << b;
}
