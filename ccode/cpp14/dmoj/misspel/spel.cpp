#include <iostream>
#include <string>
using namespace std;

int main() {
int count,pos;
string spel,out;
cin >> count;
while(count!=0) {
cin >> pos >> spel;
pos = pos-1;
spel.erase(pos, 1);
out.append(spel);
if(count!=1) {
out.append("\n");
}
count--;
}
cout << out;
}
