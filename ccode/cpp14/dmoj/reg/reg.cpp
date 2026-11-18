#include <iostream>
using namespace std;

int main() {
int a,b,c;
cin >> a;
c=0;
while(a!=0) {
cin >> b;
c = c + b;
a--;
}
if(c>200) {
cout << "Over maximum capacity!";
} else {
int d = 200 - c;
cout << d;
}
}

