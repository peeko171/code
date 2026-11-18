#include <iostream>
#include <string>
using namespace std;

int main()
{
cout << "calc v1.1 by graham" << endl;
cout << "x, /, +, or -" << endl;
string operation;
cin >> operation;
cout << endl;
if (operation == "x")
{
cout << "input first number to multiply" << endl;
double a,b;
cin >> a;
cout << "input second number for multiply" << endl;
cin >> b;
double c = a*b;
cout << endl << "answer is: " << c << endl;
}
else if (operation == "/")
{
cout << "input first number to divide" << endl;
double a,b;
cin >> a;
cout << endl << "second number to divide" << endl;
cin >> b;
double c = a/b;
cout << "answer is: " << c << endl;
}
else if (operation == "+")
{
cout << endl << "enter first number to add" << endl;
double a,b,c;
cin >> a;
cout << endl << "input second number to add" << endl;
cin >> b;
c = a+b;
cout << "answer is: " << c << endl;
}
else if (operation == "-")
{
cout << endl << "enter first number to subtract" << endl;
double a,b,c;
cin >> a;
cout << endl << "enter second number to subtract" << endl;
cin >> b;
c = a-b;
cout << "answer is: " << c << endl;
} else {
cout << "input is not x,/,-,or +" << endl;
}
}
