#include <iostream>
#include <string>
using namespace std;

int main() {
int count,strings;
string inn,out;
cin >> count;
while(count!=0) {
cin >> inn;
strings = 0;
while(strings<(inn.size()+1)/2) {
out+=(inn[strings]);
strings++;
strings++;
}
cout << out << endl;
out = "";
count--;
}
}

