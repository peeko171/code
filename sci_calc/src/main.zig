const std = @import("std");

const Error = error{
    UnexpectedCharacter,
    MissingParenthesis,
    UnknownFunction,
    UnknownConstant,
    DivisionByZero,
    DomainError,
};

const Parser = struct {
    text: []const u8,
    pos: usize = 0,

    fn skipWhitespace(self: *Parser) void {
        while (self.pos < self.text.len) : (self.pos += 1) {
            switch (self.text[self.pos]) {
                ' ', '\t', '\r', '\n' => {},
                else => break,
            }
        }
    }

    fn parse(self: *Parser) Error!f64 {
        const value = try self.parseExpression();
        self.skipWhitespace();
        if (self.pos != self.text.len) return error.UnexpectedCharacter;
        return value;
    }

    fn parseExpression(self: *Parser) Error!f64 {
        var value = try self.parseTerm();
        while (true) {
            self.skipWhitespace();
            if (self.pos >= self.text.len) break;
            if (self.text[self.pos] == '+') {
                self.pos += 1;
                value += try self.parseTerm();
            } else if (self.text[self.pos] == '-') {
                self.pos += 1;
                value -= try self.parseTerm();
            } else break;
        }
        return value;
    }

    fn parseTerm(self: *Parser) Error!f64 {
        var value = try self.parseUnary();
        while (true) {
            self.skipWhitespace();
            if (self.pos >= self.text.len) break;
            if (self.text[self.pos] == '*') {
                self.pos += 1;
                value *= try self.parseUnary();
            } else if (self.text[self.pos] == '/') {
                self.pos += 1;
                const divisor = try self.parseUnary();
                if (divisor == 0) return error.DivisionByZero;
                value /= divisor;
            } else break;
        }
        return value;
    }

    fn parseUnary(self: *Parser) Error!f64 {
        self.skipWhitespace();
        if (self.pos < self.text.len and self.text[self.pos] == '-') {
            self.pos += 1;
            return -(try self.parseUnary());
        }
        if (self.pos < self.text.len and self.text[self.pos] == '+') {
            self.pos += 1;
            return try self.parseUnary();
        }
        return self.parsePower();
    }

    fn parsePower(self: *Parser) Error!f64 {
        var value = try self.parsePrimary();
        self.skipWhitespace();
        if (self.pos < self.text.len and self.text[self.pos] == '^') {
            self.pos += 1;
            const exponent = try self.parseUnary();
            value = std.math.pow(f64, value, exponent);
        }
        return value;
    }

    fn parsePrimary(self: *Parser) Error!f64 {
        self.skipWhitespace();
        if (self.pos >= self.text.len) return error.UnexpectedCharacter;

        if (self.text[self.pos] == '(') {
            self.pos += 1;
            const value = try self.parseExpression();
            self.skipWhitespace();
            if (self.pos >= self.text.len or self.text[self.pos] != ')')
                return error.MissingParenthesis;
            self.pos += 1;
            return try self.parsePostfix(value);
        }

        if (isDigit(self.text[self.pos]) or self.text[self.pos] == '.') {
            return self.parseNumber();
        }

        if (isIdentifierStart(self.text[self.pos])) {
            return self.parseIdentifier();
        }

        return error.UnexpectedCharacter;
    }

    fn parseNumber(self: *Parser) Error!f64 {
        const start = self.pos;
        while (self.pos < self.text.len and isDigit(self.text[self.pos])) : (self.pos += 1) {}
        if (self.pos < self.text.len and self.text[self.pos] == '.') {
            self.pos += 1;
            while (self.pos < self.text.len and isDigit(self.text[self.pos])) : (self.pos += 1) {}
        }

        if (self.pos < self.text.len and
            (self.text[self.pos] == 'e' or self.text[self.pos] == 'E'))
        {
            self.pos += 1;
            if (self.pos < self.text.len and
                (self.text[self.pos] == '+' or self.text[self.pos] == '-'))
                self.pos += 1;
            const exponent_start = self.pos;
            while (self.pos < self.text.len and isDigit(self.text[self.pos])) : (self.pos += 1) {}
            if (self.pos == exponent_start) return error.UnexpectedCharacter;
        }

        const parsed = std.fmt.parseFloat(f64, self.text[start..self.pos]) catch
            return error.UnexpectedCharacter;
        return try self.parsePostfix(parsed);
    }

    fn parseIdentifier(self: *Parser) Error!f64 {
        const start = self.pos;
        while (self.pos < self.text.len and isIdentifierPart(self.text[self.pos])) : (self.pos += 1) {}
        const name = self.text[start..self.pos];

        self.skipWhitespace();
        if (self.pos < self.text.len and self.text[self.pos] == '(') {
            self.pos += 1;
            const argument = try self.parseExpression();
            self.skipWhitespace();
            if (self.pos >= self.text.len or self.text[self.pos] != ')')
                return error.MissingParenthesis;
            self.pos += 1;

            const value = if (std.mem.eql(u8, name, "sin"))
                std.math.sin(argument)
            else if (std.mem.eql(u8, name, "cos"))
                std.math.cos(argument)
            else if (std.mem.eql(u8, name, "tan"))
                std.math.tan(argument)
            else if (std.mem.eql(u8, name, "asin"))
                if (argument < -1 or argument > 1) return error.DomainError else std.math.asin(argument)
            else if (std.mem.eql(u8, name, "acos"))
                if (argument < -1 or argument > 1) return error.DomainError else std.math.acos(argument)
            else if (std.mem.eql(u8, name, "atan"))
                std.math.atan(argument)
            else if (std.mem.eql(u8, name, "sqrt"))
                if (argument < 0) return error.DomainError else std.math.sqrt(argument)
            else if (std.mem.eql(u8, name, "ln"))
                if (argument <= 0) return error.DomainError else std.math.log(f64, std.math.e, argument)
            else if (std.mem.eql(u8, name, "log"))
                if (argument <= 0) return error.DomainError else std.math.log10(argument)
            else if (std.mem.eql(u8, name, "exp"))
                std.math.exp(argument)
            else if (std.mem.eql(u8, name, "abs"))
                @abs(argument)
            else
                return error.UnknownFunction;

            return try self.parsePostfix(value);
        }

        const value = if (std.mem.eql(u8, name, "pi"))
            std.math.pi
        else if (std.mem.eql(u8, name, "e"))
            std.math.e
        else
            return error.UnknownConstant;
        return try self.parsePostfix(value);
    }

    fn parsePostfix(self: *Parser, value: f64) Error!f64 {
        var result = value;
        while (true) {
            self.skipWhitespace();
            if (self.pos >= self.text.len or self.text[self.pos] != '!')
                break;
            self.pos += 1;
            if (result < 0 or result != @trunc(result) or result > 170)
                return error.DomainError;
            result = factorial(result);
        }
        return result;
    }
};

fn isDigit(char: u8) bool {
    return char >= '0' and char <= '9';
}

fn isIdentifierStart(char: u8) bool {
    return (char >= 'a' and char <= 'z') or (char >= 'A' and char <= 'Z');
}

fn isIdentifierPart(char: u8) bool {
    return isIdentifierStart(char) or isDigit(char);
}

fn factorial(value: f64) f64 {
    var result: f64 = 1;
    var i: usize = 2;
    while (@as(f64, @floatFromInt(i)) <= value) : (i += 1) {
        result *= @as(f64, @floatFromInt(i));
    }
    return result;
}

fn evaluate(text: []const u8) Error!f64 {
    var parser = Parser{ .text = text };
    return parser.parse();
}

fn printError(writer: anytype, err: Error) void {
    const message = switch (err) {
        error.UnexpectedCharacter => "unexpected character",
        error.MissingParenthesis => "missing closing parenthesis",
        error.UnknownFunction => "unknown function",
        error.UnknownConstant => "unknown constant",
        error.DivisionByZero => "division by zero",
        error.DomainError => "domain error",
    };
    writer.print("Error: {s}\n", .{message}) catch {};
}

pub fn main() !void {
    const allocator = std.heap.page_allocator;
    const args = try std.process.argsAlloc(allocator);
    defer std.process.argsFree(allocator, args);

    var expression = std.ArrayList(u8){};
    defer expression.deinit(allocator);

    if (args.len > 1) {
        for (args[1..], 0..) |arg, index| {
            if (index != 0) try expression.append(allocator, ' ');
            try expression.appendSlice(allocator, arg);
        }
        const result = evaluate(expression.items) catch |err| {
            printError(std.fs.File.stderr().deprecatedWriter(), err);
            return;
        };
        std.fs.File.stdout().deprecatedWriter().print("{d}\n", .{result}) catch {};
        return;
    }

    const out = std.fs.File.stdout().deprecatedWriter();
    out.print("Scientific calculator\nType an expression or 'quit' to exit.\n", .{}) catch {};

    var line: [4096]u8 = undefined;
    while (true) {
        out.print("> ") catch {};
        const n = std.posix.read(0, &line) catch break;
        if (n == 0) break;
        var end = n;
        while (end > 0 and (line[end - 1] == '\n' or line[end - 1] == '\r'))
            end -= 1;
        const text = line[0..end];
        if (std.mem.eql(u8, text, "quit") or std.mem.eql(u8, text, "exit")) break;
        if (text.len == 0) continue;

        const result = evaluate(text) catch |err| {
            printError(std.fs.File.stderr().deprecatedWriter(), err);
            continue;
        };
        out.print("{d}\n", .{result}) catch {};
    }
}

test "basic arithmetic" {
    try std.testing.expectApproxEqAbs(try evaluate("2 + 3 * 4"), 14.0, 1e-12);
    try std.testing.expectApproxEqAbs(try evaluate("(2 + 3) * 4"), 20.0, 1e-12);
}

test "powers factorials and constants" {
    try std.testing.expectApproxEqAbs(try evaluate("2^3^2"), 512.0, 1e-12);
    try std.testing.expectApproxEqAbs(try evaluate("5!"), 120.0, 1e-12);
    try std.testing.expectApproxEqAbs(try evaluate("pi"), std.math.pi, 1e-12);
}

test "scientific functions" {
    try std.testing.expectApproxEqAbs(try evaluate("sqrt(9)"), 3.0, 1e-12);
    try std.testing.expectApproxEqAbs(try evaluate("sin(pi / 2)"), 1.0, 1e-12);
    try std.testing.expectApproxEqAbs(try evaluate("log(100)"), 2.0, 1e-12);
}
