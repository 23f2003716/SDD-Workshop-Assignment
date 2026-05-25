## ADDED Requirements

### Requirement: Robust Indian Location Identification
The system SHALL properly identify Indian locations (cities, towns) and resolve them to accurate latitude and longitude coordinates.

#### Scenario: User provides a local Indian city name
- **WHEN** the user enters an Indian city name (e.g., "Bengaluru", "Chennai")
- **THEN** the system resolves it to the correct coordinates using a geocoding service.
