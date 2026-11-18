#include <iostream>

int main() {
    double first;
    char operation;
    double second;

    std::cout << "Enter first number: ";
    if (!(std::cin >> first)) {
        std::cout << "Invalid number.\n";
        return 1;
    }

    std::cout << "Enter operator (+, -, *, /): ";
    std::cin >> operation;

    std::cout << "Enter second number: ";
    if (!(std::cin >> second)) {
        std::cout << "Invalid number.\n";
        return 1;
    }

    double result;
    switch (operation) {
        case '+':
            result = first + second;
            break;
        case '-':
            result = first - second;
            break;
        case '*':
            result = first * second;
            break;
        case '/':
            if (second == 0) {
                std::cout << "Cannot divide by zero.\n";
                return 1;
            }
            result = first / second;
            break;
        default:
            std::cout << "Invalid operator.\n";
            return 1;
    }

    std::cout << "Result: " << result << '\n';
    return 0;
}
