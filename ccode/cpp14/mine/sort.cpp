#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int count;
    int choice;
    cout << "1 for string sort, 2 for int sort\n";
    cin >> choice;
    if(choice==1) {
        vector<string> vec1;
        string in1;
        cout << "how many strings to sort?\n";
        cin >> count;
        cout << "input strings seperated by spaces\n";
        while(count!=0) {
            cin >> in1;
            vec1.push_back(in1);
            count--;
        }
        int sizes = vec1.size();
        int pos = 0;
        cout << "sorted: " << endl;
        sort(vec1.begin(),vec1.end());
        while(sizes!=0) {
            cout << vec1[pos] << " ";
            sizes--;
            pos++;
        }
cout << endl;
    } else if(choice==2) {
        vector<int> vec2;
        int in2;
        cout << "how many integers to sort?\n";
        cin >> count;
        cout << "input integers seperated by spaces\n";
        while(count!=0) {
            cin >> in2;
            vec2.push_back(in2);
            count--;
        }
        sort(vec2.begin(),vec2.end());
        int sizes2 = vec2.size();
        int pos = 0;
        cout << "sorted: " << endl;
        while(sizes2!=0) {
            cout << vec2[pos] << " ";
            pos++;
            sizes2--;
        }
cout << endl;
    }
}
