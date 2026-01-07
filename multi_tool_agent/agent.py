"""
Multi-tool agent with Gemini 2.5 Pro that includes:
- Mock weather lookup tool
- Custom calculator tool
"""
from google.adk.agents import Agent


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.
    
    This is a mock weather lookup tool that simulates weather data retrieval.
    
    Args:
        city (str): The name of the city for which to retrieve the weather report.
    
    Returns:
        dict: A dictionary containing status and weather report or error message.
    """
    # Mock weather data for demonstration
    mock_weather_data = {
        "new york": {
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 22 degrees "
                "Celsius (72 degrees Fahrenheit). Wind speed: 10 mph. Humidity: 65%."
            ),
        },
        "london": {
            "status": "success",
            "report": (
                "The weather in London is cloudy with a temperature of 15 degrees "
                "Celsius (59 degrees Fahrenheit). Wind speed: 8 mph. Humidity: 75%."
            ),
        },
        "tokyo": {
            "status": "success",
            "report": (
                "The weather in Tokyo is partly cloudy with a temperature of 18 degrees "
                "Celsius (64 degrees Fahrenheit). Wind speed: 12 mph. Humidity: 60%."
            ),
        },
        "sydney": {
            "status": "success",
            "report": (
                "The weather in Sydney is sunny with a temperature of 25 degrees "
                "Celsius (77 degrees Fahrenheit). Wind speed: 15 mph. Humidity: 55%."
            ),
        },
    }
    
    city_lower = city.lower().strip()
    if city_lower in mock_weather_data:
        return mock_weather_data[city_lower]
    else:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available. "
                           f"Available cities: New York, London, Tokyo, Sydney.",
        }


def calculate(expression: str) -> dict:
    """Performs mathematical calculations on a given expression.
    
    This custom calculator tool can evaluate basic arithmetic expressions including
    addition, subtraction, multiplication, division, and exponentiation.
    
    Args:
        expression (str): A mathematical expression to evaluate (e.g., "2 + 2", 
                         "10 * 5", "100 / 4", "2 ** 3").
    
    Returns:
        dict: A dictionary containing status, result, and the original expression.
    """
    try:
        # Safely evaluate the mathematical expression
        # Only allow basic math operations for security
        allowed_chars = set("0123456789+-*/.() ")
        
        # Check for exponentiation operator
        if "**" in expression:
            allowed_chars.add("*")
            # Replace ** with ** for eval (already present)
        
        # Remove spaces and check if expression contains only allowed characters
        cleaned_expr = expression.replace(" ", "")
        if not all(c in allowed_chars or c.isdigit() for c in cleaned_expr):
            return {
                "status": "error",
                "error_message": (
                    "Invalid expression. Only basic arithmetic operations "
                    "(+, -, *, /, **) are allowed."
                ),
                "expression": expression,
            }
        
        # Evaluate the expression safely
        result = eval(expression, {"__builtins__": {}}, {})
        
        return {
            "status": "success",
            "result": result,
            "expression": expression,
            "message": f"Calculated: {expression} = {result}",
        }
    except ZeroDivisionError:
        return {
            "status": "error",
            "error_message": "Division by zero is not allowed.",
            "expression": expression,
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Error evaluating expression: {str(e)}",
            "expression": expression,
        }


root_agent = Agent(
    name="multi_tool_agent",
    model="gemini-2.5-pro",
    description=(
        "A helpful agent that can answer questions about weather in various cities "
        "and perform mathematical calculations."
    ),
    instruction=(
        "You are a helpful assistant with access to weather information and a calculator. "
        "When users ask about weather, use the get_weather tool with the city name. "
        "When users need calculations, use the calculate tool with the mathematical expression. "
        "Always provide clear and friendly responses."
    ),
    tools=[get_weather, calculate],
)

