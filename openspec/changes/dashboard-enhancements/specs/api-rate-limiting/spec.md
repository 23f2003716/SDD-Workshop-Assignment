## ADDED Requirements

### Requirement: Rate Limit Implementation
The system SHALL implement a rate limiter that prevents exceeding third-party API quotas.

#### Scenario: API call within limits
- **WHEN** an API call is made and the rate limit has not been reached
- **THEN** the call proceeds normally.

#### Scenario: API call exceeds limit
- **WHEN** an API call is made and the rate limit is exceeded
- **THEN** the system caches the previous response or waits until the rate limit resets before making a new call.
