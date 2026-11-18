#include <iostream>
#include <string>
using namespace std;

int main() {
int a,b;
string a1,b1;
cin >> a >> b;
if(a>=90 and a<=100) {
	 a1="A";
 } else if(a>=80 and a<=89) {
	 a1="B";
 } else if(a>=70 and a<=79) {
	 a1="C";
 } else if(a>=60 and a<=69) {
	 a1="D";
 } else if(a>=0 and a<=59) {
	 a1="F";
 }
if(b>=90 and b<=100) {
	 b1="A";
 } else if(b>=80 and b<=89) {
	 b1="B";
 } else if(b>=70 and b<=79) {
	 b1="C";
 } else if(b>=60 and b<=69) {
	 b1="D";
 } else if(b>=0 and b<=59) {
	 b1="F";
 }
 if(a1==b1) {
	 cout << "Same";
 } else {
	 cout << "Different";
 }
}
