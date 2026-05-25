## MODIFIED Requirements

### Requirement: Weather Data Fetching
The system SHALL fetch current weather and basic forecast data for a user-specified location using a public API. It SHALL apply rate limiting and robust Indian location mapping to the requests.

#### Scenario: Valid location provided
- **WHEN** the user enters a valid city name or coordinates
- **THEN** the system resolves the location, retrieves, and displays the temperature, conditions, and forecast, respecting API rate limits.

#### Scenario: Invalid location provided
- **WHEN** the user enters an invalid or unfound location
- **THEN** the system displays a graceful error message indicating the data could not be retrieved.
