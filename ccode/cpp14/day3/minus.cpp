#include <iostream>
#include <string>
using namespace std;

int main()
{
int number = 100;
int count = 0;
while(count<5) 
{
int minus;
cin >> minus;
number = number - minus;
count++;
}
cout << number << endl;
}

