#include <stdio.h>

int main(void) {
    char operation;
    double left;
    double right;

    printf("Enter operation (+, -, *, /): ");
    if (scanf(" %c", &operation) != 1) {
        printf("Invalid operation.\n");
        return 1;
    }

    printf("Enter first number: ");
    if (scanf("%lf", &left) != 1) {
        printf("Invalid number.\n");
        return 1;
    }

    printf("Enter second number: ");
    if (scanf("%lf", &right) != 1) {
        printf("Invalid number.\n");
        return 1;
    }

    switch (operation) {
        case '+':
            printf("Result: %.10g\n", left + right);
            break;
        case '-':
            printf("Result: %.10g\n", left - right);
            break;
        case '*':
        case 'x':
        case 'X':
            printf("Result: %.10g\n", left * right);
            break;
        case '/':
            if (right == 0) {
                printf("Cannot divide by zero.\n");
                return 1;
            }
            printf("Result: %.10g\n", left / right);
            break;
        default:
            printf("Unsupported operation: %c\n", operation);
            return 1;
    }

    return 0;
}
