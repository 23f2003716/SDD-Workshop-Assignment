from ratelimit import limits, RateLimitException

# Nominatim allows max 1 request per second
geocode_limit = limits(calls=1, period=1)

# Weather API limit (e.g., 1 request per 2 seconds to be safe)
weather_limit = limits(calls=1, period=2)
