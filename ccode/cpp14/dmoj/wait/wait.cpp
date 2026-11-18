#include <iostream>
#include <string>
using namespace std;

int main()
{
string a,b;
int time1,wait1,waited;
cin >> a >> b;
time1 = 0;
wait1 = 0;
waited = 0;
time1 = time1 + (((a[6] - '0') * 10) + (a[7] - '0'));
time1 = time1 + ((((a[3] - '0') * 10) + (a[4] - '0')) * 60);
time1 = time1 + ((((a[0] - '0') * 10) + (a[1] - '0')) * 3600);
wait1 = wait1 + (((b[6] - '0') * 10) + (b[7] - '0'));
wait1 = wait1 + ((((b[3] - '0') * 10) + (b[4] - '0')) * 60);
wait1 = wait1 + ((((b[0] - '0') * 10) + (b[1] - '0')) * 3600);
waited = wait1 - time1;
cout << waited;
}
