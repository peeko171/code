#include <cctype>
#include <cmath>
#include <iostream>
#include <stdexcept>
#include <string>

class ScientificCalculator {
public:
    void setDegrees(bool value) {
        degrees = value;
    }

    double evaluate(const std::string& input) {
        expression = input;
        position = 0;
        double value = parseExpression();
        skipSpaces();
        if (position != expression.size()) {
            throw std::runtime_error("unexpected character '" +
                                     std::string(1, expression[position]) + "'");
        }
        return value;
    }

private:
    std::string expression;
    std::size_t position = 0;
    bool degrees = false;

    void skipSpaces() {
        while (position < expression.size() &&
               std::isspace(static_cast<unsigned char>(expression[position]))) {
            ++position;
        }
    }

    double parseExpression() {
        double value = parseTerm();
        while (true) {
            skipSpaces();
            if (position < expression.size() &&
                expression[position] == '+') {
                ++position;
                value += parseTerm();
            } else if (position < expression.size() &&
                       expression[position] == '-') {
                ++position;
                value -= parseTerm();
            } else {
                return value;
            }
        }
    }

    double parseTerm() {
        double value = parseUnary();
        while (true) {
            skipSpaces();
            if (position < expression.size() &&
                expression[position] == '*') {
                ++position;
                value *= parseUnary();
            } else if (position < expression.size() &&
                       expression[position] == '/') {
                ++position;
                double divisor = parseUnary();
                if (divisor == 0.0) {
                    throw std::runtime_error("division by zero");
                }
                value /= divisor;
            } else if (position < expression.size() &&
                       expression[position] == '%') {
                ++position;
                value = std::fmod(value, parseUnary());
            } else {
                return value;
            }
        }
    }

    double parseUnary() {
        skipSpaces();
        if (position < expression.size() && expression[position] == '+') {
            ++position;
            return parseUnary();
        }
        if (position < expression.size() && expression[position] == '-') {
            ++position;
            return -parseUnary();
        }
        return parsePower();
    }

    double parsePower() {
        double value = parsePrimary();
        skipSpaces();
        if (position < expression.size() && expression[position] == '^') {
            ++position;
            value = std::pow(value, parseUnary());
        }
        return value;
    }

    double parsePrimary() {
        skipSpaces();
        if (position >= expression.size()) {
            throw std::runtime_error("missing value");
        }

        if (expression[position] == '(') {
            ++position;
            double value = parseExpression();
            skipSpaces();
            if (position >= expression.size() || expression[position] != ')') {
                throw std::runtime_error("missing closing parenthesis");
            }
            ++position;
            return value;
        }

        if (std::isalpha(static_cast<unsigned char>(expression[position]))) {
            return parseName();
        }
        if (std::isdigit(static_cast<unsigned char>(expression[position])) ||
            expression[position] == '.') {
            return parseNumber();
        }

        throw std::runtime_error("unexpected character '" +
                                 std::string(1, expression[position]) + "'");
    }

    double parseNumber() {
        std::size_t start = position;
        while (position < expression.size() &&
               std::isdigit(static_cast<unsigned char>(expression[position]))) {
            ++position;
        }
        if (position < expression.size() && expression[position] == '.') {
            ++position;
            while (position < expression.size() &&
                   std::isdigit(static_cast<unsigned char>(expression[position]))) {
                ++position;
            }
        }
        if (position < expression.size() &&
            (expression[position] == 'e' || expression[position] == 'E')) {
            ++position;
            if (position < expression.size() &&
                (expression[position] == '+' || expression[position] == '-')) {
                ++position;
            }
            std::size_t exponentStart = position;
            while (position < expression.size() &&
                   std::isdigit(static_cast<unsigned char>(expression[position]))) {
                ++position;
            }
            if (exponentStart == position) {
                throw std::runtime_error("invalid scientific notation");
            }
        }
        return std::stod(expression.substr(start, position - start));
    }

    double parseName() {
        std::size_t start = position;
        while (position < expression.size() &&
               std::isalpha(static_cast<unsigned char>(expression[position]))) {
            ++position;
        }
        std::string name = expression.substr(start, position - start);

        for (char& ch : name) {
            ch = static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
        }

        if (name == "pi") {
            return std::acos(-1.0);
        }
        if (name == "e") {
            return std::exp(1.0);
        }

        skipSpaces();
        if (position >= expression.size() || expression[position] != '(') {
            throw std::runtime_error("unknown name '" + name + "'");
        }
        ++position;
        double argument = parseExpression();
        skipSpaces();
        if (position >= expression.size() || expression[position] != ')') {
            throw std::runtime_error("missing closing parenthesis");
        }
        ++position;

        double radians = degrees ? argument * std::acos(-1.0) / 180.0 : argument;
        if (name == "sqrt") return std::sqrt(argument);
        if (name == "abs") return std::fabs(argument);
        if (name == "sin") return std::sin(radians);
        if (name == "cos") return std::cos(radians);
        if (name == "tan") return std::tan(radians);
        if (name == "asin") {
            if (argument < -1.0 || argument > 1.0) throw std::runtime_error("asin domain error");
            double result = std::asin(argument);
            return degrees ? result * 180.0 / std::acos(-1.0) : result;
        }
        if (name == "acos") {
            if (argument < -1.0 || argument > 1.0) throw std::runtime_error("acos domain error");
            double result = std::acos(argument);
            return degrees ? result * 180.0 / std::acos(-1.0) : result;
        }
        if (name == "atan") {
            double result = std::atan(argument);
            return degrees ? result * 180.0 / std::acos(-1.0) : result;
        }
        if (name == "ln") {
            if (argument <= 0.0) throw std::runtime_error("ln domain error");
            return std::log(argument);
        }
        if (name == "log") {
            if (argument <= 0.0) throw std::runtime_error("log domain error");
            return std::log10(argument);
        }
        if (name == "exp") return std::exp(argument);
        if (name == "floor") return std::floor(argument);
        if (name == "ceil") return std::ceil(argument);

        throw std::runtime_error("unknown function '" + name + "'");
    }
};

void printHelp() {
    std::cout << "Scientific calculator\n"
              << "Commands: help, deg, rad, quit\n"
              << "Operators: +  -  *  /  %  ^  ( )\n"
              << "Functions: sin cos tan asin acos atan sqrt abs ln log exp floor ceil\n"
              << "Constants: pi e\n";
}

int main() {
    ScientificCalculator calculator;
    std::cout << "Scientific calculator (radians). Type 'help' for commands.\n";

    std::string line;
    while (true) {
        std::cout << "> ";
        if (!std::getline(std::cin, line)) {
            break;
        }

        std::string command;
        for (char ch : line) {
            command += static_cast<char>(std::tolower(static_cast<unsigned char>(ch)));
        }

        if (command == "quit" || command == "exit") {
            break;
        }
        if (command == "help") {
            printHelp();
            continue;
        }
        if (command == "deg" || command == "degrees") {
            calculator.setDegrees(true);
            std::cout << "Angle mode: degrees\n";
            continue;
        }
        if (command == "rad" || command == "radians") {
            calculator.setDegrees(false);
            std::cout << "Angle mode: radians\n";
            continue;
        }
        if (command.find_first_not_of(" \t\r\n") == std::string::npos) {
            continue;
        }

        try {
            double answer = calculator.evaluate(line);
            std::cout << answer << '\n';
        } catch (const std::exception& error) {
            std::cerr << "Error: " << error.what() << '\n';
        }
    }
    return 0;
}
