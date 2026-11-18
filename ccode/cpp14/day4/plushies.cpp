#include <iostream>
#include <string>
using namespace std;

int main()
{
int height, crashes, plushies, plushiesheight;
cin >> height >> plushies;
while(plushies!=0)
{
cin >> plushiesheight;
if(plushiesheight>=height)
{
crashes++;
}
plushies--;
}
cout << crashes << endl;
}

