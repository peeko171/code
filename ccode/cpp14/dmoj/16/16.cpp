#include <iostream>
#include <string>
using namespace std;

int main()
{
int count,a,b,c;
string out;
cin >> count;
while(count!=0) {
cin >> a >> b >> c;
if(a*b==c) {
out.append("POSSIBLE DOUBLE SIGMA\n");
} else {
out.append("16 BIT S/W ONLY\n");
}
count--;
}
cout << out;
}
