#include <cmath>
#include <iostream>
#include <limits>
#include <string>

using namespace std;

int main() {
    cout << "Scientific Calculator\n";
    cout << "Operations:\n";
    cout << "  +, -, *, /, ^  (binary)\n";
    cout << "  sqrt, cbrt, abs, exp, ln, log10\n";
    cout << "  sin, cos, tan, asin, acos, atan\n";
    cout << "  factorial\n";
    cout << "  exit\n";

    while (true) {
        cout << "\nOperation: ";
        string operation;
        if (!(cin >> operation)) {
            break;
        }

        if (operation == "exit" || operation == "quit") {
            break;
        }

        double result = 0.0;
        bool valid = true;

        if (operation == "+" || operation == "-" || operation == "*" ||
            operation == "/" || operation == "^") {
            double left, right;
            cout << "First number: ";
            if (!(cin >> left)) {
                cout << "Invalid number.\n";
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                continue;
            }
            cout << "Second number: ";
            if (!(cin >> right)) {
                cout << "Invalid number.\n";
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                continue;
            }

            if (operation == "+") {
                result = left + right;
            } else if (operation == "-") {
                result = left - right;
            } else if (operation == "*") {
                result = left * right;
            } else if (operation == "/") {
                if (right == 0.0) {
                    cout << "Cannot divide by zero.\n";
                    continue;
                }
                result = left / right;
            } else {
                result = pow(left, right);
            }
        } else {
            double value;
            cout << "Number: ";
            if (!(cin >> value)) {
                cout << "Invalid number.\n";
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                continue;
            }

            if (operation == "sqrt") {
                valid = value >= 0.0;
                if (valid) result = sqrt(value);
            } else if (operation == "cbrt") {
                result = cbrt(value);
            } else if (operation == "abs") {
                result = fabs(value);
            } else if (operation == "exp") {
                result = exp(value);
            } else if (operation == "ln") {
                valid = value > 0.0;
                if (valid) result = log(value);
            } else if (operation == "log10") {
                valid = value > 0.0;
                if (valid) result = log10(value);
            } else if (operation == "sin") {
                result = sin(value);
            } else if (operation == "cos") {
                result = cos(value);
            } else if (operation == "tan") {
                result = tan(value);
            } else if (operation == "asin") {
                valid = value >= -1.0 && value <= 1.0;
                if (valid) result = asin(value);
            } else if (operation == "acos") {
                valid = value >= -1.0 && value <= 1.0;
                if (valid) result = acos(value);
            } else if (operation == "atan") {
                result = atan(value);
            } else if (operation == "factorial") {
                if (value < 0.0 || value != floor(value) || value > 170.0) {
                    valid = false;
                } else {
                    unsigned int n = static_cast<unsigned int>(value);
                    result = 1.0;
                    for (unsigned int i = 2; i <= n; ++i) {
                        result *= i;
                    }
                }
            } else {
                cout << "Unsupported operation: " << operation << "\n";
                continue;
            }
        }

        if (!valid) {
            cout << "Invalid value for this operation.\n";
        } else if (isfinite(result)) {
            cout << "Result: " << result << "\n";
        } else {
            cout << "Result is out of range.\n";
        }
    }

    return 0;
}
