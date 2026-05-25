## Context

The current dashboard relies on standard `pip` for dependency management and lacks safeguards for external API calls, making it vulnerable to rate-limiting by the weather service. Furthermore, Indian location identification needs to be robust enough to handle local names and map them effectively. `uv init --bare` has already been run.

## Goals / Non-Goals

**Goals:**
- Fully migrate the project to `uv` for package management.
- Implement an API rate-limiting mechanism to avoid exceeding third-party limits.
- Enhance weather location identification to properly handle Indian cities/regions.

**Non-Goals:**
- Replacing the Streamlit framework.
- Adding complex distributed rate-limiting (e.g., Redis); simple in-memory or file-based rate-limiting is sufficient for a local dashboard.

## Decisions

- **Package Manager**: `uv`. It's fast and the user has already started using it. We will use it to manage dependencies and virtual environments.
- **Rate Limiting Strategy**: Implement a custom decorator or use the `ratelimit` library combined with `st.cache_data` to ensure API calls are throttled and responses are cached appropriately.
- **Location Identification**: Use `geopy` with the Nominatim geocoder (or a similar reliable geocoder) to robustly resolve Indian location strings to latitude/longitude coordinates, which can then be passed to the weather API.

## Risks / Trade-offs

- **Risk**: `geopy`'s Nominatim service itself has strict usage policies.
  **Mitigation**: The implemented rate limiter must also apply to the geocoding requests to ensure we do not violate Nominatim's terms of service (max 1 request per second).
- **Risk**: `uv` might handle some legacy dependencies differently than `pip`.
  **Mitigation**: Explicitly pin versions of `streamlit`, `requests`, and `geopy` in `pyproject.toml`.
