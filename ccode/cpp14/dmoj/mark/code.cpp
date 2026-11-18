#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
vector<int> marks;
int count,mark;
cin >> count;
while(count!=0) {
cin >> mark;
marks.push_back(mark);
count--;
}
sort(marks.begin(),marks.end());
cout << marks[0];
}
