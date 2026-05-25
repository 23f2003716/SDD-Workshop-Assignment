## ADDED Requirements

### Requirement: Weather Data Fetching
The system SHALL fetch current weather and basic forecast data for a user-specified location using a public API.

#### Scenario: Valid location provided
- **WHEN** the user enters a valid city name or coordinates
- **THEN** the system retrieves and displays the temperature, conditions, and forecast.

#### Scenario: Invalid location provided
- **WHEN** the user enters an invalid or unfound location
- **THEN** the system displays a graceful error message indicating the data could not be retrieved.
