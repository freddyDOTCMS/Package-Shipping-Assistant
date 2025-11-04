
"""
Data module for DemoLivery AI package shipping assistant.
This module contains the shipping destinations data structure with pricing and services.
"""

# Shipping destinations data structure with pricing and services
# Each origin country has its cities and available destinations with pricing and service options
all_destinations = {
    "United States": {
        "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"],
        "destinations": [
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 8.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 45.00},
                    "Drop in home": {"base": 35.00},
                    "Express": {"base": 75.00}
                }
            },
            {
                "country": "Mexico", 
                "cities": ["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Tijuana"],
                "per_lb": 9.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 55.00},
                    "Drop in home": {"base": 45.00},
                    "Express": {"base": 85.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 12.00,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 85.00},
                    "Drop in home": {"base": 75.00},
                    "Express": {"base": 125.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 13.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 90.00},
                    "Drop in home": {"base": 80.00},
                    "Express": {"base": 130.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 12.50,
                "departure_day": "Friday",
                "pricing": {
                    "Pick from home": {"base": 88.00},
                    "Drop in home": {"base": 78.00},
                    "Express": {"base": 128.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 13.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 92.00},
                    "Drop in home": {"base": 82.00},
                    "Express": {"base": 132.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 14.00,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 95.00},
                    "Drop in home": {"base": 85.00},
                    "Express": {"base": 135.00}
                }
            },
            {
                "country": "Japan", 
                "cities": ["Tokyo", "Osaka", "Nagoya", "Sapporo", "Fukuoka"],
                "per_lb": 18.00,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 120.00},
                    "Drop in home": {"base": 110.00},
                    "Express": {"base": 160.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 20.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 140.00},
                    "Drop in home": {"base": 130.00},
                    "Express": {"base": 180.00}
                }
            }
        ]
    },
    "Canada": {
        "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton", "Ottawa", "Winnipeg", "Quebec City", "Hamilton", "Kitchener"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 8.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 42.00},
                    "Drop in home": {"base": 32.00},
                    "Express": {"base": 72.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 11.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 82.00},
                    "Drop in home": {"base": 72.00},
                    "Express": {"base": 122.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 12.00,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 85.00},
                    "Drop in home": {"base": 75.00},
                    "Express": {"base": 125.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 12.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 87.00},
                    "Drop in home": {"base": 77.00},
                    "Express": {"base": 127.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 19.50,
                "departure_day": "Friday",
                "pricing": {
                    "Pick from home": {"base": 135.00},
                    "Drop in home": {"base": 125.00},
                    "Express": {"base": 175.00}
                }
            }
        ]
    },
    "Mexico": {
        "cities": ["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Tijuana", "Ciudad Juarez", "Leon", "Zapopan", "Monterrey", "Nezahualcoyotl"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 9.00,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 52.00},
                    "Drop in home": {"base": 42.00},
                    "Express": {"base": 82.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 10.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 58.00},
                    "Drop in home": {"base": 48.00},
                    "Express": {"base": 88.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 14.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 95.00},
                    "Drop in home": {"base": 85.00},
                    "Express": {"base": 135.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 14.50,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 98.00},
                    "Drop in home": {"base": 88.00},
                    "Express": {"base": 138.00}
                }
            }
        ]
    },
    "United Kingdom": {
        "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool", "Leeds", "Sheffield", "Edinburgh", "Bristol", "Cardiff"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 11.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 80.00},
                    "Drop in home": {"base": 70.00},
                    "Express": {"base": 120.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 11.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 78.00},
                    "Drop in home": {"base": 68.00},
                    "Express": {"base": 118.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 6.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 35.00},
                    "Drop in home": {"base": 25.00},
                    "Express": {"base": 65.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 6.00,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 32.00},
                    "Drop in home": {"base": 22.00},
                    "Express": {"base": 62.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 7.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 38.00},
                    "Drop in home": {"base": 28.00},
                    "Express": {"base": 68.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 7.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 42.00},
                    "Drop in home": {"base": 32.00},
                    "Express": {"base": 72.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 18.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 130.00},
                    "Drop in home": {"base": 120.00},
                    "Express": {"base": 170.00}
                }
            }
        ]
    },
    "Germany": {
        "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt", "Stuttgart", "Dusseldorf", "Dortmund", "Essen", "Leipzig"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 12.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 85.00},
                    "Drop in home": {"base": 75.00},
                    "Express": {"base": 125.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 12.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 83.00},
                    "Drop in home": {"base": 73.00},
                    "Express": {"base": 123.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 6.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 33.00},
                    "Drop in home": {"base": 23.00},
                    "Express": {"base": 63.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 5.50,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 28.00},
                    "Drop in home": {"base": 18.00},
                    "Express": {"base": 58.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 6.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 35.00},
                    "Drop in home": {"base": 25.00},
                    "Express": {"base": 65.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 7.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 38.00},
                    "Drop in home": {"base": 28.00},
                    "Express": {"base": 68.00}
                }
            },
            {
                "country": "Japan", 
                "cities": ["Tokyo", "Osaka", "Nagoya", "Sapporo", "Fukuoka"],
                "per_lb": 17.00,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 115.00},
                    "Drop in home": {"base": 105.00},
                    "Express": {"base": 155.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 19.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 135.00},
                    "Drop in home": {"base": 125.00},
                    "Express": {"base": 175.00}
                }
            }
        ]
    },
    "France": {
        "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier", "Bordeaux", "Lille"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 12.00,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 83.00},
                    "Drop in home": {"base": 73.00},
                    "Express": {"base": 123.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 11.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 81.00},
                    "Drop in home": {"base": 71.00},
                    "Express": {"base": 121.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 5.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 30.00},
                    "Drop in home": {"base": 20.00},
                    "Express": {"base": 60.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 5.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 26.00},
                    "Drop in home": {"base": 16.00},
                    "Express": {"base": 56.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 6.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 32.00},
                    "Drop in home": {"base": 22.00},
                    "Express": {"base": 62.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 6.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 35.00},
                    "Drop in home": {"base": 25.00},
                    "Express": {"base": 65.00}
                }
            },
            {
                "country": "Japan", 
                "cities": ["Tokyo", "Osaka", "Nagoya", "Sapporo", "Fukuoka"],
                "per_lb": 16.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 112.00},
                    "Drop in home": {"base": 102.00},
                    "Express": {"base": 152.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 18.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 132.00},
                    "Drop in home": {"base": 122.00},
                    "Express": {"base": 172.00}
                }
            }
        ]
    },
    "Spain": {
        "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza", "Malaga", "Murcia", "Palma", "Las Palmas", "Bilbao"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 13.00,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 87.00},
                    "Drop in home": {"base": 77.00},
                    "Express": {"base": 127.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 12.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 85.00},
                    "Drop in home": {"base": 75.00},
                    "Express": {"base": 125.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 6.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 36.00},
                    "Drop in home": {"base": 26.00},
                    "Express": {"base": 66.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 6.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 33.00},
                    "Drop in home": {"base": 23.00},
                    "Express": {"base": 63.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 5.50,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 30.00},
                    "Drop in home": {"base": 20.00},
                    "Express": {"base": 60.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 6.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 32.00},
                    "Drop in home": {"base": 22.00},
                    "Express": {"base": 62.00}
                }
            },
            {
                "country": "Mexico", 
                "cities": ["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Tijuana"],
                "per_lb": 13.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 92.00},
                    "Drop in home": {"base": 82.00},
                    "Express": {"base": 132.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 19.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 138.00},
                    "Drop in home": {"base": 128.00},
                    "Express": {"base": 178.00}
                }
            }
        ]
    },
    "Italy": {
        "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo", "Genoa", "Bologna", "Florence", "Bari", "Catania"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 13.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 90.00},
                    "Drop in home": {"base": 80.00},
                    "Express": {"base": 130.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 13.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 88.00},
                    "Drop in home": {"base": 78.00},
                    "Express": {"base": 128.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 7.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 40.00},
                    "Drop in home": {"base": 30.00},
                    "Express": {"base": 70.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 6.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 36.00},
                    "Drop in home": {"base": 26.00},
                    "Express": {"base": 66.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 6.00,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 33.00},
                    "Drop in home": {"base": 23.00},
                    "Express": {"base": 63.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 5.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 30.00},
                    "Drop in home": {"base": 20.00},
                    "Express": {"base": 60.00}
                }
            },
            {
                "country": "Japan", 
                "cities": ["Tokyo", "Osaka", "Nagoya", "Sapporo", "Fukuoka"],
                "per_lb": 17.00,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 115.00},
                    "Drop in home": {"base": 105.00},
                    "Express": {"base": 155.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 20.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 140.00},
                    "Drop in home": {"base": 130.00},
                    "Express": {"base": 180.00}
                }
            }
        ]
    },
    "Japan": {
        "cities": ["Tokyo", "Osaka", "Nagoya", "Sapporo", "Fukuoka", "Kobe", "Kyoto", "Kawasaki", "Saitama", "Hiroshima"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 17.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 115.00},
                    "Drop in home": {"base": 105.00},
                    "Express": {"base": 155.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 17.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 113.00},
                    "Drop in home": {"base": 103.00},
                    "Express": {"base": 153.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 16.50,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 110.00},
                    "Drop in home": {"base": 100.00},
                    "Express": {"base": 150.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 16.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 108.00},
                    "Drop in home": {"base": 98.00},
                    "Express": {"base": 148.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 15.50,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 105.00},
                    "Drop in home": {"base": 95.00},
                    "Express": {"base": 145.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 15.80,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 107.00},
                    "Drop in home": {"base": 97.00},
                    "Express": {"base": 147.00}
                }
            },
            {
                "country": "Australia", 
                "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
                "per_lb": 18.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 125.00},
                    "Drop in home": {"base": 115.00},
                    "Express": {"base": 165.00}
                }
            }
        ]
    },
    "Australia": {
        "cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Gold Coast", "Newcastle", "Canberra", "Sunshine Coast", "Wollongong"],
        "destinations": [
            {
                "country": "United States", 
                "cities": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
                "per_lb": 19.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 135.00},
                    "Drop in home": {"base": 125.00},
                    "Express": {"base": 175.00}
                }
            },
            {
                "country": "Canada", 
                "cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Edmonton"],
                "per_lb": 19.00,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 133.00},
                    "Drop in home": {"base": 123.00},
                    "Express": {"base": 173.00}
                }
            },
            {
                "country": "United Kingdom", 
                "cities": ["London", "Birmingham", "Manchester", "Glasgow", "Liverpool"],
                "per_lb": 18.00,
                "departure_day": "Thursday",
                "pricing": {
                    "Pick from home": {"base": 125.00},
                    "Drop in home": {"base": 115.00},
                    "Express": {"base": 165.00}
                }
            },
            {
                "country": "Germany", 
                "cities": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt"],
                "per_lb": 18.50,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 130.00},
                    "Drop in home": {"base": 120.00},
                    "Express": {"base": 170.00}
                }
            },
            {
                "country": "France", 
                "cities": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice"],
                "per_lb": 18.20,
                "departure_day": "Wednesday",
                "pricing": {
                    "Pick from home": {"base": 127.00},
                    "Drop in home": {"base": 117.00},
                    "Express": {"base": 167.00}
                }
            },
            {
                "country": "Spain", 
                "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza"],
                "per_lb": 18.80,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 132.00},
                    "Drop in home": {"base": 122.00},
                    "Express": {"base": 172.00}
                }
            },
            {
                "country": "Italy", 
                "cities": ["Rome", "Milan", "Naples", "Turin", "Palermo"],
                "per_lb": 19.20,
                "departure_day": "Monday",
                "pricing": {
                    "Pick from home": {"base": 134.00},
                    "Drop in home": {"base": 124.00},
                    "Express": {"base": 174.00}
                }
            },
            {
                "country": "Japan", 
                "cities": ["Tokyo", "Osaka", "Nagoya", "Sapporo", "Fukuoka"],
                "per_lb": 17.50,
                "departure_day": "Tuesday",
                "pricing": {
                    "Pick from home": {"base": 120.00},
                    "Drop in home": {"base": 110.00},
                    "Express": {"base": 160.00}
                }
            }
        ]
    }
}

# Service descriptions for better user understanding
service_descriptions = {
    "Pick from home": "We'll pick up your package from your home address at a scheduled time",
    "Drop in home": "You drop off your package at our nearest service center",
    "Express": "Priority shipping with faster delivery times and enhanced tracking"
}

# Available service options
available_services = ["Pick from home", "Drop in home", "Express"]

# Tracking packages data - simulated packages currently in tracking
tracking_packages = [
    {
        "tracking_number": "TRK123456789",
        "origin": {
            "country": "United States",
            "city": "New York"
        },
        "destination": {
            "country": "Canada",
            "city": "Toronto"
        },
        "weight": 15.5,
        "services": ["Pick from home", "Express"],
        "status": "In Transit",
        "last_update": "2024-01-15 14:30:00",
        "estimated_delivery": "2024-01-18"
    },
    {
        "tracking_number": "TRK987654321",
        "origin": {
            "country": "United Kingdom",
            "city": "London"
        },
        "destination": {
            "country": "Germany",
            "city": "Berlin"
        },
        "weight": 8.2,
        "services": ["Drop in home"],
        "status": "Out for Delivery",
        "last_update": "2024-01-15 09:15:00",
        "estimated_delivery": "2024-01-15"
    },
    {
        "tracking_number": "TRK456789123",
        "origin": {
            "country": "Australia",
            "city": "Sydney"
        },
        "destination": {
            "country": "United States",
            "city": "Los Angeles"
        },
        "weight": 22.0,
        "services": ["Pick from home", "Drop in home", "Express"],
        "status": "Package Picked Up",
        "last_update": "2024-01-14 16:45:00",
        "estimated_delivery": "2024-01-20"
    },
    {
        "tracking_number": "TRK789123456",
        "origin": {
            "country": "France",
            "city": "Paris"
        },
        "destination": {
            "country": "Spain",
            "city": "Madrid"
        },
        "weight": 5.8,
        "services": ["Express"],
        "status": "Delivered",
        "last_update": "2024-01-15 11:20:00",
        "estimated_delivery": "2024-01-15"
    },
    {
        "tracking_number": "TRK321654987",
        "origin": {
            "country": "Japan",
            "city": "Tokyo"
        },
        "destination": {
            "country": "Italy",
            "city": "Rome"
        },
        "weight": 12.3,
        "services": ["Pick from home", "Express"],
        "status": "In Transit",
        "last_update": "2024-01-15 13:00:00",
        "estimated_delivery": "2024-01-19"
    },
    {
        "tracking_number": "TRK147258369",
        "origin": {
            "country": "Mexico",
            "city": "Mexico City"
        },
        "destination": {
            "country": "United States",
            "city": "Chicago"
        },
        "weight": 18.7,
        "services": ["Drop in home"],
        "status": "Package Picked Up",
        "last_update": "2024-01-15 10:30:00",
        "estimated_delivery": "2024-01-17"
    },
    {
        "tracking_number": "TRK963852741",
        "origin": {
            "country": "Canada",
            "city": "Vancouver"
        },
        "destination": {
            "country": "United Kingdom",
            "city": "Manchester"
        },
        "weight": 9.1,
        "services": ["Pick from home"],
        "status": "In Transit",
        "last_update": "2024-01-15 12:45:00",
        "estimated_delivery": "2024-01-18"
    },
    {
        "tracking_number": "TRK852963741",
        "origin": {
            "country": "Germany",
            "city": "Munich"
        },
        "destination": {
            "country": "France",
            "city": "Lyon"
        },
        "weight": 6.4,
        "services": ["Express"],
        "status": "Out for Delivery",
        "last_update": "2024-01-15 08:20:00",
        "estimated_delivery": "2024-01-15"
    },
    {
        "tracking_number": "TRK741852963",
        "origin": {
            "country": "Spain",
            "city": "Barcelona"
        },
        "destination": {
            "country": "Italy",
            "city": "Milan"
        },
        "weight": 11.2,
        "services": ["Drop in home", "Express"],
        "status": "In Transit",
        "last_update": "2024-01-15 15:10:00",
        "estimated_delivery": "2024-01-16"
    },
    {
        "tracking_number": "TRK369258147",
        "origin": {
            "country": "Italy",
            "city": "Naples"
        },
        "destination": {
            "country": "Australia",
            "city": "Melbourne"
        },
        "weight": 25.6,
        "services": ["Pick from home", "Express"],
        "status": "Package Picked Up",
        "last_update": "2024-01-14 14:00:00",
        "estimated_delivery": "2024-01-22"
    }
]

# Status descriptions for tracking packages
tracking_status_descriptions = {
    "Package Picked Up": "Package has been collected from the sender and is being processed",
    "In Transit": "Package is currently being transported to its destination",
    "Out for Delivery": "Package is out for final delivery to the recipient",
    "Delivered": "Package has been successfully delivered to the recipient"
}
