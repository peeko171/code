#include <iostream>
using namespace std;

int main() {
int r,g,b;
int count;
int pinks = 0;
cin >> count;
while(count!=0) {
cin >> r >> g >> b;
if(r>=240 and r<=255 and g>=0 and g<=200 and b>=95 and b<=220) {
pinks++;
}
count--;
}
cout << pinks;
}
