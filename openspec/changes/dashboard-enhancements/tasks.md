## 1. Package Management Migration

- [x] 1.1 Remove `requirements.txt` (if exists) and manage dependencies with `uv` (using `pyproject.toml`).
- [x] 1.2 Add `streamlit`, `requests`, `ratelimit`, and `geopy` dependencies using `uv add`.
- [x] 1.3 Verify virtual environment setup and app execution via `uv run`.

## 2. Implement API Rate Limiting

- [x] 2.1 Create a utility module for rate limiting API calls.
- [x] 2.2 Decorate the existing weather/geocoding fetching functions with the rate limiter (e.g., max 1 request per second for geocoding).
- [x] 2.3 Implement error handling and Streamlit caching (`st.cache_data`) to serve stale data when rate limits are exceeded.

## 3. Implement Indian Location Identification

- [x] 3.1 Integrate `geopy` (Nominatim) into the location resolution logic.
- [x] 3.2 Add specific handling (e.g., appending ", India" to queries) to prioritize Indian cities when resolving ambiguous names.
- [x] 3.3 Test location resolution with various Indian city names (e.g., "Delhi", "Bengaluru", "Pune").

## 4. Integration and Testing

- [x] 4.1 Ensure the weather forecast module seamlessly uses the new location and rate-limiting modules.
- [x] 4.2 Test the full Streamlit dashboard to confirm performance and reliability improvements without exceeding API quotas.
