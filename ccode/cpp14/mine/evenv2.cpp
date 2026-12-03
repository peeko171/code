#include <iostream>
#include <string>
using namespace std;

int main()
{
int count,number;
cin >> count;
number = 0;
while(count!=0)
{
if((number%2)==0)
{
cout << number << endl;
}
count--;
number++;
}
}

