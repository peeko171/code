#include <iostream>

int main()
{
    double first;
    double second;
    char operation;

    std::cout << "Enter an operation (+, -, *, /): ";
    if (!(std::cin >> operation)) {
        std::cerr << "Invalid operation.\n";
        return 1;
    }

    std::cout << "Enter two numbers: ";
    if (!(std::cin >> first >> second)) {
        std::cerr << "Invalid numbers.\n";
        return 1;
    }

    switch (operation) {
    case '+':
        std::cout << first + second << '\n';
        break;
    case '-':
        std::cout << first - second << '\n';
        break;
    case '*':
    case 'x':
        std::cout << first * second << '\n';
        break;
    case '/':
        if (second == 0) {
            std::cerr << "Cannot divide by zero.\n";
            return 1;
        }
        std::cout << first / second << '\n';
        break;
    default:
        std::cerr << "Unsupported operation.\n";
        return 1;
    }

    return 0;
}
