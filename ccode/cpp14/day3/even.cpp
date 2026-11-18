#include <iostream>
#include <string>
using namespace std;

int main()
{
int count = 100;
while(count!=0)
{
if((count%10)==0)
{
cout << count << endl;
} else if((count%10)==2) {
cout << count << endl;
} else if((count%10)==4) {
cout << count << endl;
} else if((count%10)==6) {
cout << count << endl;
} else if((count%10)==8) {
cout << count << endl;
} else if((count%10)==0) {
cout << count << endl;
}
count--;
}
}
