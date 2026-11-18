#include <iostream>
#include <string>
using namespace std;

int main()
{
int count,number;
count = 100;
number = 0;
while(count!=0)
{
if((number%2)==1)
{
cout << number << endl;
}
count--;
number++;
}
}

