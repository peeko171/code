#include <iostream>
#include <vector>
#include <string>
using namespace std;

int main() {
vector<string> words;
int count;
string in;
cin >> count;
while(count!=0) {
cin >> in;
words.push_back(in);
count--;
}
int sizee = words.size();
int sizeee = sizee;
int word = 0;
int sizeeee = 0;
while(sizeeee<sizeee) {
cout << words[word] << "\n";
word++;
sizee++;
}
}
