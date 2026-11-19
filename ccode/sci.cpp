#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>

using namespace std;

bool readNumber(const char* prompt, double& value)
{
    cout << prompt;
    if (!(cin >> value)) {
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        cout << "Invalid number.\n";
        return false;
    }
    return true;
}

void printResult(double value)
{
    if (isnan(value)) {
        cout << "Result: undefined (not a number)\n";
    } else if (isinf(value)) {
        cout << "Result: undefined (infinite)\n";
    } else {
        cout << "Result: " << setprecision(12) << value << '\n';
    }
}

int main()
{
    cout << "Scientific Calculator\n";

    while (true) {
        cout << "\nOperations:\n"
             << "  +  -  *  /  ^\n"
             << "  sqrt  sin  cos  tan\n"
             << "  log10  ln  abs  pi  e\n"
             << "  q to quit\n"
             << "Choose an operation: ";

        string operation;
        if (!(cin >> operation)) {
            break;
        }

        if (operation == "q" || operation == "Q") {
            break;
        }

        double a = 0.0;
        double b = 0.0;
        double result = 0.0;

        if (operation == "+" || operation == "-" || operation == "*" ||
            operation == "/" || operation == "^") {
            if (!readNumber("First number: ", a) ||
                !readNumber("Second number: ", b)) {
                continue;
            }

            if (operation == "+") {
                result = a + b;
            } else if (operation == "-") {
                result = a - b;
            } else if (operation == "*") {
                result = a * b;
            } else if (operation == "/") {
                if (b == 0.0) {
                    cout << "Error: cannot divide by zero.\n";
                    continue;
                }
                result = a / b;
            } else {
                result = pow(a, b);
            }
        } else if (operation == "sqrt" || operation == "sin" ||
                   operation == "cos" || operation == "tan" ||
                   operation == "log10" || operation == "ln" ||
                   operation == "abs") {
            if (!readNumber("Number: ", a)) {
                continue;
            }

            if (operation == "sqrt") {
                if (a < 0.0) {
                    cout << "Error: the number is outside this operation's domain.\n";
                    continue;
                }
                result = sqrt(a);
            } else if (operation == "sin") {
                result = sin(a);
            } else if (operation == "cos") {
                result = cos(a);
            } else if (operation == "tan") {
                result = tan(a);
            } else if (operation == "log10") {
                if (a <= 0.0) {
                    cout << "Error: the number is outside this operation's domain.\n";
                    continue;
                }
                result = log10(a);
            } else if (operation == "ln") {
                if (a <= 0.0) {
                    cout << "Error: the number is outside this operation's domain.\n";
                    continue;
                }
                result = log(a);
            } else {
                result = fabs(a);
            }
        } else if (operation == "pi") {
            result = acos(-1.0);
        } else if (operation == "e") {
            result = exp(1.0);
        } else {
            cout << "Unknown operation.\n";
            continue;
        }

        printResult(result);
    }

    return 0;
}
