#include <iostream>
#include <string>
using namespace std;

void hello(string name) {
	cout << "hello " << name << "!" << endl;
}

int main()
{
string names;
cin >> names;
hello(names);
}
