#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
vector<double> mangascore1;
vector<string> manga1;
double mangascore;
string manga;
int count;
cin >> count;
while(count!=0) {
cin >> manga >> mangascore;
manga1.push_back(manga);
mangascore1.push_back(mangascore);
count--;
}
auto out = max_element(mangascore1.begin(),mangascore1.end());
int out1 = out - mangascore1.begin();
cout << manga1[out1];
}
