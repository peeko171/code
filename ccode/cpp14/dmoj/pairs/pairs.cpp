#include <iostream>
#include <string>
using namespace std;

int main() {
int ready = 0;
cout << "Ready" << endl;
string in;
while(in!="  ") {
getline(cin,in);
if(in=="  ") {
break;
}
if((in[0]=='q' and in[1]=='p') or (in[0]=='p' and in[1]=='q')) {
cout << "Mirrored pair" << endl;
} else if((in[0]=='b' and in[1]=='d') or (in[0]=='d' and in[1]=='b')) {
cout << "Mirrored pair" << endl;
} else {
cout << "Ordinary pair" << endl;
ready = 1;
}
}
}
