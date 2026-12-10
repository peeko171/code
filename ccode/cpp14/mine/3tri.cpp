#include <iostream>
using namespace std;
void spaces(int space) {
    space+=1;
    while(space!=0) {
        cout << " ";
        space--;
    }
}

void stars(int star) {
    star+=1;
    while(star!=0) {
        cout << "*";
        star--;
    }
}

void tr1(int a) {
    for(int count = a;count!=0;count--) {
        for(int longs = count;longs!=0;longs--) {
            cout << "*";
        }
        cout << endl;
    }
}

void tr2(int b) {
    int ohio = b;
    for(int count2 = 0;count2!=ohio+1;count2++) {
        for(int longs2 = count2;longs2!=0;longs2--) {
            cout << "*";
        }
        cout << endl;
    }
}

void tr3(int c) {
    int space2 = c-1;
    int star2 = 0;
    for(int count3 = c;count3!=0;count3--) {
        spaces(space2);
        stars(star2);
        star2++;
        space2--;
        cout << endl;
    }
}

void tr4(int d) {
    int space3 = 0;
    int star3 = d;
    for(int count4 = d;count4!=0;count4--) {
        spaces(space3);
        stars(star3);
        star3--;
        space3++;
        cout << endl;
    }
}
int main() {
    int tri1, tri2, tri3, tri4;
    cin >> tri1 >> tri2 >> tri3 >> tri4;
    tr1(tri1);
    tr2(tri2);
    tr3(tri3);
    cout << endl;
    tr4(tri4);
}