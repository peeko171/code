#include <iostream>
#include <string>
using namespace std;

void hello(string name) {
	cout << "hello " << name << "!" << endl;
}

bool a(bool b) {
	if(b == true) {
		return true;
	} else {
		return false;
	}
}
int main()
{
string names;
cin >> names;
hello(names);
bool c;
cin >> c;
cout << a(c) << endl;
}
