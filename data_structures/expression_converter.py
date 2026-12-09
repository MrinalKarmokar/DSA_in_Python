class ExpressionConverter:
    """
    A class to convert infix expressions to postfix and prefix notations.
    """
    def __init__(self, expression):
        """
        Initializes the converter with an infix expression.
        """
        self.expression = expressi
        self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}

    def _is_operand(self, char):
        """Checks if a character is an operand (alphanumeric)."""
        return char.isalnum()

    def to_postfix(self):
        """
        Converts the stored infix expression to postfix notation.
        """
        stack = []
        output = []

        for char in self.expression:
            if self._is_operand(char):
                output.append(char)
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                if stack and stack[-1] == '(':
                    stack.pop() # Discard the '('
            else: # Operator
                while (stack and stack[-1] != '(' and 
                       self.precedence.get(char, 0) <= self.precedence.get(stack[-1], 0)):
                    output.append(stack.pop())
                stack.append(char)

        while stack:
            output.append(stack.pop())

        return "".join(output)

    def to_prefix(self):
        """
        Converts the stored infix expression to prefix notation.
        """
        # Step 1 & 2: Reverse expression and swap parentheses
        reversed_expr = list(self.expression[::-1])
        for i in range(len(reversed_expr)):
            if reversed_expr[i] == '(':
                reversed_expr[i] = ')'
            elif reversed_expr[i] == ')':
                reversed_expr[i] = '('
        
        # Step 3: Apply postfix conversion to the modified expression
        # We need a temporary converter for this intermediate step
        temp_converter = ExpressionConverter("".join(reversed_expr))
        # Handle right-associativity for '^' in the prefix context
        temp_converter.precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 4} # Give ^ higher precedence to push first
        
        # A slightly modified postfix logic for prefix conversion
        stack = []
        output = []

        for char in temp_converter.expression:
            if self._is_operand(char):
                output.append(char)
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                stack.pop()
            else: # Operator
                # For prefix, pop when precedence is GREATER, not >=
                while (stack and stack[-1] != '(' and
                       self.precedence.get(char, 0) < self.precedence.get(stack[-1], 0)):
                    output.append(stack.pop())
                stack.append(char)

        while stack:
            output.append(stack.pop())

        # Step 4: Reverse the result
        return "".join(output)[::-1]


if __name__ == '__main__':
    infix_expression = input('Enter infix expression: ')
    converter = ExpressionConverter(infix_expression)

    print('Infix Notation: ', infix_expression)
    
    postfix_result = converter.to_postfix()
    print('Postfix Notation:', postfix_result)

    prefix_result = converter.to_prefix()
    print('Prefix Notation:', prefix_result)
