#include <iostream>
#include <string>
using namespace std;

int main() {
string in;
int faces,count;
faces=0;
cin >> count;
while(count!=0) {
cin >> in;
if(in=="face") {
faces++;
}
count--;
}
cout << faces;
}
