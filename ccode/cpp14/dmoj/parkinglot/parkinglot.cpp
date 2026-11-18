#include <iostream>
#include <string>
using namespace std;

int main()
{
int x,y;
x = 0;
y = 0;
int count;
cin >> count;
int move;
string dir;
while(count!=0)
{
cin >> dir >> move;
if(dir=="North")
{
y = y + move;
} else if(dir=="South")
{
y = y - move;
} else if(dir=="East")
{
x = x + move;
} else if(dir=="West")
{
x = x - move;
}
count--;
}
cout << x << " " << y;
}

