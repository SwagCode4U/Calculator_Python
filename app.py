# Import necessary modules from the Flask library
from flask import Flask, render_template, request, jsonify

# Create a new Flask web application instance
app = Flask(__name__)

# Define a route for the home page ('/')
@app.route('/')
def index():
    # Render and return the HTML template 'index.html' when the home page is accessed
    return render_template('index.html')

# Define a route to handle calculations ('/calculate') that accepts POST requests
@app.route('/calculate', methods=['POST'])
def calculate():
    # Get the JSON data sent in the request
    data = request.json
    
    # Convert the first number from the JSON data to a float
    num1 = float(data['num1'])
    
    # Convert the second number from the JSON data to a float
    num2 = float(data['num2'])
    
    # Get the operation (add, subtract, multiply, divide) from the JSON data
    operation = data['operation']

    # Perform the calculation based on the specified operation
    if operation == 'add':
        # If the operation is 'add', calculate the sum of num1 and num2
        result = num1 + num2
    elif operation == 'subtract':
        # If the operation is 'subtract', calculate the difference between num1 and num2
        result = num1 - num2
    elif operation == 'multiply':
        # If the operation is 'multiply', calculate the product of num1 and num2
        result = num1 * num2
    elif operation == 'divide':
        # If the operation is 'divide', calculate the quotient of num1 and num2
        # Check if num2 is not zero to avoid division by zero
        result = num1 / num2 if num2 != 0 else 'Error'  # Return 'Error' if num2 is zero
    else:
        # If the operation is not recognized, return an 'Invalid operation' message
        result = 'Invalid operation'

    # Return the result as a JSON response
    return jsonify(result=result)

# Check if this script is being run directly (not imported as a module)
if __name__ == '__main__':
    # Run the Flask application in debug mode (provides detailed error messages)
    app.run(debug=True)