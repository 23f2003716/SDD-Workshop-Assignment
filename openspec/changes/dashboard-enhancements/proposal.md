## Why

The current Streamlit dashboard needs performance and reliability improvements. Using `uv` for package management provides faster dependency resolution, rate-limiting APIs prevents excessive calls that could lead to being blocked by third-party services, and proper Indian location identification ensures the weather module is accurate and relevant for the user.

## What Changes

- Switch the project's package management from pip/requirements.txt to `uv`.
- Implement API rate-limiting to prevent excessive requests to the weather service.
- Enhance the location parsing in the weather module to properly identify and handle Indian cities and regions.

## Capabilities

### New Capabilities
- `api-rate-limiting`: Implement rate limits on API calls to external services.
- `indian-location-mapping`: Enhance location identification specifically for Indian regions.

### Modified Capabilities
- `weather-forecast`: Update the weather capability to utilize the new rate-limiting and location mapping systems.

## Impact

- **Dependencies**: Transitioning to `uv` for dependency management.
- **APIs**: External API calls will now be wrapped with a rate-limiting mechanism.
- **Weather Module**: Will be more accurate for Indian locations and resilient to rate limits.
