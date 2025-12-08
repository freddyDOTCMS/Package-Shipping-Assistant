"""
Functions module for DemoLivery AI package shipping assistant.
This module contains the function definitions and tools configuration for the AI assistant.
"""

# Function definition for finding shipping destinations
# Function definition for checking if a route is allowed
route_allowed_function = {
    "name": "get_route_information",
    "description": """
    Find the options and price to a route, also you can use this function to get all the destinations for a origin 
    If this funtion retun a json with a success attribute equals to false then it means that we not support this route
    """,
    "parameters": {
        "type": "object",
        "properties": {
            "origin_country": {
                "type": "string",
                "description": "Origin country from where the package is sent",
            },
            "origin_city": {
                "type": "string",
                "description": "Origin city from where the package is sent, never used a country here",
            },
            "destination_country": {
                "type": "string",
                "description": "Destination country where the package is being sent",
            },
            "destination_city": {
                "type": "string",
                "description": "Destination city where the package is being sent, never used a country here",
            }
        },
        "required": ["origin_country"],
        "additionalProperties": False
    }
}

# Function definition for calculating exact shipping price
calculate_price_function = {
    "name": "calculate_shipping_price",
    "description": """
    Calculate the exact shipping price for a package based on weight and selected services.
    This function sums the base prices of all selected services and adds the weight-based cost.
    Available services: "Pick from home", "Drop in home", "Express".
    Multiple services can be selected and their base prices will be summed together.
    """,
    "parameters": {
        "type": "object",
        "properties": {
            "origin_country": {
                "type": "string",
                "description": "Origin country from where the package is sent",
            },
            "destination_country": {
                "type": "string",
                "description": "Destination country where the package is being sent",
            },
            "package_weight_lb": {
                "type": "number",
                "description": "Package weight in pounds (must be greater than 0)",
            },
            "selected_services": {
                "type": "array",
                "items": {
                    "type": "string",
                    "enum": ["Pick from home", "Drop in home", "Express"]
                },
                "description": "List of selected services. Multiple services can be selected and their base prices will be summed.",
                "minItems": 1
            }
        },
        "required": ["origin_country", "destination_country", "package_weight_lb", "selected_services"],
        "additionalProperties": False
    }
}

# Function definition for tracking packages
tracking_function = {
    "name": "get_package_tracking_info",
    "description": """
    Get detailed tracking information for a package using its tracking number.
    This function searches for a package in the tracking system and returns comprehensive information
    including current status, origin, destination, weight, selected services, last update time, and estimated delivery date.
    Available services include: "Pick from home", "Drop in home", and "Express".
    If this funtion return result.success equals to false then it means that the package does not exists
    """,
    "parameters": {
        "type": "object",
        "properties": {
            "tracking_number": {
                "type": "string",
                "description": "The tracking number of the package to look up (e.g., 'TRK123456789')",
            }
        },
        "required": ["tracking_number"],
        "additionalProperties": False
    }
}

# Function definition for tracking packages
get_estimated_arrival_date = {
    "name": "get_estimated_arrival_date",
    "description": """
     Get the estimated arrival date, this function calculate the arrival date for a package
     taking the origin country, the destinations country and the departure date

     If this funtion return result.success equals to false then it means that the route does not exists
    """,
    "parameters": {
        "type": "object",
        "properties": {
            "origin_country": {
                "type": "string",
                "description": "Origin country from where the package is sent",
            },
            "destination_country": {
                "type": "string",
                "description": "Destination country where the package is being sent",
            },
            "departure_date": {
                "type": "string",
                "description": "This is the departure date it can be relative date as tomorrow, next week, next monday, etc"
            }
        },
        "required": ["departure_date", "origin_country", "destination_country"],
        "additionalProperties": False
    }
}

book_pick_from_home= {
    "name": "book_pick_from_home",
    "description": """
     Book a vist to pick the packge from home
    """,
    "parameters": {
        "type": "object",
        "properties": {
            "address": {
                "type": "string",
                "description": "Address to pick the package",
            },
            "date": {
                "type": "date",
                "description": "date to pick the packge"
            }
        },
        "required": ["address", "date"],
        "additionalProperties": False
    }
}

# Tools array containing all available functions
tools = [
    {"type": "function", "function": route_allowed_function},
    {"type": "function", "function": calculate_price_function},
    {"type": "function", "function": tracking_function},
    #{"type": "function", "function": get_estimated_arrival_date},
    #{"type": "function", "function": book_pick_from_home}
]
