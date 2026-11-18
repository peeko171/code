#include <iostream>
using namespace std;

int main() {
double a;
int b,count;
cin >> a;
count=0;
b=a;
while(b!=1) {
if(b%2==0) {
a = a / 2;
b=a;
} else {
a = a * 3 + 1;
b=a;
}
count++;
}
cout << count;
}
