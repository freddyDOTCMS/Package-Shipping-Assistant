"""
Tools module for DemoLivery AI package shipping assistant.
This module contains various utility functions and methods for package shipping operations.
"""

from data import all_destinations, tracking_packages, tracking_status_descriptions
from datetime import date,timedelta,datetime
import dateparser
import calendar

def book_pick_from_home(address, date):
    """
        Book a vist to pick the packge from home

        Args:
        address: Address to pick the package
        date: date to pick the packge
    """

    print(f'Scheduled book for {date} and address {adress}')


def get_estimated_arrival_date(origin_country, destination_country, departure_date):
    """
    Get the estimated arrival date 

    Arg:
        origin_country (str): Origin country
        destination_country (str): Destination country (optional - if None, returns all destinations)
        departure_date(string): Departure date it can be a relative date like tomorrow, next week

    Returns: 
        dict: with the estimated date, if the success attribute is false then it means that something wrong happend    
    """

    if origin_country not in all_destinations:
        return {
            "success": False,
            "error": f"Origin country '{origin_country}' not found in our service areas",
            "data": None
        }

    if not destination_country or destination_country.lower() in ["null", "n/a", "none", ""]:
        return {
            "success": True,
            "origin": {
                "country": origin_country,
                "city": origin_city,
                "available_cities": all_destinations[origin_country]["cities"]
            },
            "destinations": origin_destinations,
            "total_destinations": len(origin_destinations)
        }

    origin_destinations = all_destinations[origin_country]["destinations"];

        # Find specific destination information
    destination_info = None
    for dest in origin_destinations:
        if dest["country"] == destination_country:
            destination_info = dest.copy()
            break

    if not destination_info:
        return {
            "success": False,
            "error": f"Destination country '{destination_country}' not available from {origin_country}",
            "data": None
        }


    weekday_name = destination_info['departure_day'].capitalize()
    current_date = date.today() + timedelta(days=1)

    while calendar.day_name[current_date.weekday()] !=  weekday_name:
       current_date = current_date + timedelta(days=1)


    if not current_date:
        return {
            "success": False
        }
  
    settings = {}
    settings["RELATIVE_BASE"] = datetime.combine(current_date, datetime.min.time())

    return  (dateparser.parse(departure_date, settings=settings)).date()

                 

def get_route_information(origin_country=None, origin_city=None, destination_country=None, destination_city=None):
    """
    Get detailed route information including pricing and services for a shipping route.
    
    Args:
        origin_country (str): Origin country
        origin_city (str): Origin city
        destination_country (str): Destination country (optional - if None, returns all destinations)
        destination_city (str): Destination city (optional)
        
    Returns:
        dict: Route information including pricing, services, and availability
    """
    # Check if origin country exists in our data
    if origin_country not in all_destinations:
        return {
            "success": False,
            "error": f"Origin country '{origin_country}' not found in our service areas",
            "data": None
        }
    
    # Check if origin city exists in the origin country (only if city is provided and valid)
    if origin_city and origin_city.lower() not in ["null", "n/a", "none", ""]:
        if origin_city not in all_destinations[origin_country]["cities"]:
            return {
                "success": False,
                "error": f"Origin city '{origin_city}' not found in {origin_country}",
                "data": None
            }
    
    # Get all destinations for the origin country
    origin_destinations = all_destinations[origin_country]["destinations"]
    
    # If no specific destination country is provided, return all destinations
    if not destination_country or destination_country.lower() in ["null", "n/a", "none", "", "not specified"]:
        return {
            "success": True,
            "origin": {
                "country": origin_country,
                "city": origin_city,
                "available_cities": all_destinations[origin_country]["cities"]
            },
            "destinations": origin_destinations,
            "total_destinations": len(origin_destinations)
        }
    
    # Find specific destination information
    destination_info = None
    for dest in origin_destinations:
        if dest["country"] == destination_country:
            destination_info = dest.copy()
            break
    
    if not destination_info:
        return {
            "success": False,
            "error": f"Destination country '{destination_country}' not available from {origin_country}",
            "data": None
        }
    
    # If destination city is specified, validate it
    if destination_city and destination_city.lower() not in ["null", "n/a", "none", "", "not specified"]:
        if destination_city not in destination_info["cities"]:
            return {
                "success": False,
                "error": f"Destination city '{destination_city}' not available in {destination_country}",
                "data": None
            }
        # Filter to only the specified city
        destination_info["cities"] = [destination_city]
    
    return {
        "success": True,
        "origin": {
            "country": origin_country,
            "city": origin_city,
            "available_cities": all_destinations[origin_country]["cities"]
        },
        "destination": destination_info,
        "pricing": destination_info["pricing"],
        "services": {
            "available_services": ["Pick from home", "Drop in home", "Express"],
            "service_descriptions": {
                "Pick from home": "We'll pick up your package from your home address at a scheduled time",
                "Drop in home": "You drop off your package at our nearest service center",
                "Express": "Priority shipping with faster delivery times and enhanced tracking"
            }
        }
    }


def calculate_shipping_price(origin_country, destination_country, package_weight_lb, selected_services):
    """
    Calculate the exact shipping price for a package based on weight and selected services.
    
    Args:
        origin_country (str): Origin country
        destination_country (str): Destination country
        package_weight_lb (float): Package weight in pounds
        selected_services (list): List of selected services (e.g., ["Pick from home", "Express"])
        
    Returns:
        dict: Detailed price breakdown including base service costs, weight cost, and total
    """
    # Validate origin country exists
    if origin_country not in all_destinations:
        return {
            "success": False,
            "error": f"Origin country '{origin_country}' not found in our service areas",
            "data": None
        }
    
    # Find the destination information
    destination_info = None
    for dest in all_destinations[origin_country]["destinations"]:
        if dest["country"] == destination_country:
            destination_info = dest.copy()
            break
    
    if not destination_info:
        return {
            "success": False,
            "error": f"Destination country '{destination_country}' not available from {origin_country}",
            "data": None
        }
    
    package_weight_lb_number = float(package_weight_lb)

    # Validate package weight
    if  package_weight_lb_number <= 0:
        return {
            "success": False,
            "error": "Package weight must be greater than 0",
            "data": None
        }
    
    # Validate selected services
    available_services = ["Pick from home", "Drop in home", "Express"]
    if not selected_services:
        return {
            "success": False,
            "error": "At least one service must be selected",
            "data": None
        }
    
    invalid_services = [service for service in selected_services if service not in available_services]
    if invalid_services:
        return {
            "success": False,
            "error": f"Invalid services selected: {', '.join(invalid_services)}. Available services: {', '.join(available_services)}",
            "data": None
        }
    
    # Calculate base service costs
    base_service_costs = {}
    total_base_cost = 0.0
    
    for service in selected_services:
        if service in destination_info["pricing"]:
            base_price = destination_info["pricing"][service]["base"]
            base_service_costs[service] = base_price
            total_base_cost += base_price
    
    # Calculate weight-based cost
    per_lb_price = destination_info["per_lb"]
    weight_cost = package_weight_lb_number * per_lb_price
    
    # Calculate total cost
    total_cost = total_base_cost + weight_cost
    
    return {
        "success": True,
        "origin_country": origin_country,
        "destination_country": destination_country,
        "package_weight_lb": package_weight_lb,
        "selected_services": selected_services,
        "price_breakdown": {
            "base_service_costs": base_service_costs,
            "total_base_cost": round(total_base_cost, 2),
            "weight_cost": round(weight_cost, 2),
            "per_lb_price": per_lb_price,
            "total_cost": round(total_cost, 2)
        },
        "summary": {
            "services": f"{', '.join(selected_services)}",
            "weight": f"{package_weight_lb} lbs",
            "total_price": f"${total_cost:.2f}"
        }
    }


def get_package_tracking_info(tracking_number):
    """
    Get detailed tracking information for a package using its tracking number.
    
    Args:
        tracking_number (str): The tracking number to search for
        
    Returns:
        dict: Package tracking information including status, origin, destination, weight, and delivery estimates
    """
    # Validate tracking number input
    if not tracking_number or tracking_number.strip() == "":
        return {
            "success": False,
            "error": "Tracking number is required",
            "data": None
        }
    
    # Clean and normalize the tracking number
    tracking_number = tracking_number.strip().upper()
    
    # Search for the package in tracking_packages
    package_info = None
    for package in tracking_packages:
        if package["tracking_number"] == tracking_number:
            package_info = package.copy()
            break
    
    if not package_info:
        return {
            "success": False,
            "error": f"Package with tracking number '{tracking_number}' not found",
            "data": None
        }
    
    # Get status description
    status_description = tracking_status_descriptions.get(
        package_info["status"], 
        "Status information not available"
    )
    
    # Format the response with additional helpful information
    return {
        "success": True,
        "tracking_number": package_info["tracking_number"],
        "package_info": {
            "origin": {
                "country": package_info["origin"]["country"],
                "city": package_info["origin"]["city"]
            },
            "destination": {
                "country": package_info["destination"]["country"],
                "city": package_info["destination"]["city"]
            },
            "weight": f"{package_info['weight']} lbs",
            "services": package_info["services"],
            "status": package_info["status"],
            "status_description": status_description,
            "last_update": package_info["last_update"],
            "estimated_delivery": package_info["estimated_delivery"]
        },
        "summary": {
            "route": f"{package_info['origin']['city']}, {package_info['origin']['country']} → {package_info['destination']['city']}, {package_info['destination']['country']}",
            "weight": f"{package_info['weight']} lbs",
            "services": ", ".join(package_info["services"]),
            "status": package_info["status"],
            "estimated_delivery": package_info["estimated_delivery"]
        }
    }

