# Research: Simple Script Conversion with Validated API Endpoints

## HTTP Client Library Selection

**Decision**: Use `requests` library for HTTP interactions
**Rationale**:
- Already specified in existing CLAUDE.md project dependencies
- Simple, well-documented API suitable for script-based usage
- Handles authentication headers and JSON responses cleanly
- Minimal overhead for simple HTTP operations

**Alternatives considered**:
- `urllib` (built-in): More complex API, requires more boilerplate
- `httpx`: More modern but adds unnecessary complexity for simple script
- `aiohttp`: Async features not needed for simple script execution

## Time Handling

**Decision**: Use `python-dateutil` for time calculations
**Rationale**:
- Already specified in existing project dependencies
- Robust timezone handling for KST conversion
- Good support for relative time calculations
- Handles edge cases in time arithmetic

**Alternatives considered**:
- Built-in `datetime`: Limited timezone support
- `arrow`: Additional dependency not justified for simple script
- `pendulum`: Overkill for basic time calculations

## Configuration Management

**Decision**: Use simple JSON configuration file
**Rationale**:
- Lightweight, human-readable format
- Built-in JSON support in Python standard library
- Easy to modify for different test scenarios
- No external dependencies required

**Alternatives considered**:
- YAML: Requires external dependency (pyyaml)
- TOML: Requires external dependency (tomli/tomllib)
- Environment variables: Less convenient for multiple parameters
- Command-line arguments: Conflicts with simplified script approach

## Error Handling Pattern

**Decision**: Immediate termination with full response display
**Rationale**:
- Meets specification requirement for simplified error handling
- Provides maximum debugging information
- Eliminates complexity of retry logic and recovery mechanisms
- Clear failure modes for testing scenarios

**Alternatives considered**:
- Structured logging: Adds complexity against requirements
- Partial error recovery: Against specification for simple script
- Silent failures: Would hide debugging information

## API Endpoint Validation Strategy

**Decision**: Reference existing successful API implementations in codebase
**Rationale**:
- Previous specifications (001, 002, 003) have validated working endpoints
- Existing code in `src/services/` provides proven API patterns
- Reduces risk of using non-existent endpoints

**Alternatives considered**:
- Live API discovery: Too complex for simple script
- Swagger parsing: Adds dependency and complexity
- Manual endpoint verification: Time-consuming and error-prone

## Script Architecture Pattern

**Decision**: Single linear execution flow with function decomposition
**Rationale**:
- Matches requirement for simple script design
- Easy to debug and modify
- Clear execution order
- Minimal state management

**Alternatives considered**:
- Object-oriented design: Adds unnecessary complexity
- Async/await patterns: Not needed for simple sequential operations
- Plugin architecture: Against simplification requirements

## Configuration Schema

**Decision**: Flat JSON structure with all required parameters
**Rationale**:
- Simple to understand and modify
- All parameters visible in one place
- Easy validation using basic Python techniques

**Example structure**:
```json
{
  "api_base_url": "https://snutt-api-dev.wafflestudio.com",
  "x_access_apikey": "...",
  "x_access_token": "...",
  "user_id": "...",
  "semester": "...",
  "lecture_name": "Test Lecture",
  "notification_minutes": 30,
  "time_offset_minutes": 10,
  "lecture_mode": "custom"
}
```