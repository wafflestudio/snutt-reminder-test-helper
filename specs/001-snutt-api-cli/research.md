# Research: SNUTT Lecture Reminder Testing CLI

## Technical Decisions

### Python CLI Framework Choice
**Decision**: Click framework for CLI interface
**Rationale**: Click provides excellent type annotations support, automatic help generation, parameter validation, and is widely adopted in the Python ecosystem. It aligns with our requirement for type annotations and provides better user experience than argparse.
**Alternatives considered**:
- argparse (standard library, but verbose and limited features)
- typer (modern, but newer with smaller ecosystem)
- fire (Google's library, but less control over interface)

### HTTP Client Library
**Decision**: requests library for API interactions
**Rationale**: Mature, well-documented library with excellent session management for authentication headers. Simple API that fits our straightforward HTTP needs.
**Alternatives considered**:
- httpx (async support, but not needed for CLI tool)
- urllib3 (lower level, more complex for our use case)
- aiohttp (async, but CLI doesn't need concurrency)

### Configuration Management
**Decision**: YAML configuration file with pydantic validation
**Rationale**: YAML is human-readable for credentials configuration, pydantic provides type safety and validation that aligns with our constitution requirements.
**Alternatives considered**:
- JSON (less readable, no comments)
- TOML (good for project config, but YAML better for user config)
- Environment variables only (less convenient for users)

### Time Handling Strategy
**Decision**: python-dateutil with pytz for KST timezone handling
**Rationale**: Robust timezone handling is critical for accurate time calculations. python-dateutil provides excellent parsing and manipulation capabilities.
**Alternatives considered**:
- datetime.timezone (standard library, but limited timezone data)
- pendulum (feature-rich, but heavier dependency)
- arrow (simpler API, but less robust for complex calculations)

### Data Validation
**Decision**: pydantic for input validation and data models
**Rationale**: Provides runtime type checking, automatic validation, and clear error messages. Integrates well with CLI parameter validation.
**Alternatives considered**:
- dataclasses with manual validation (more work, less features)
- marshmallow (more complex, focused on serialization)
- cerberus (pure validation, no type integration)

### Testing Strategy
**Decision**: pytest with responses library for HTTP mocking
**Rationale**: pytest is the standard for Python testing with excellent plugin ecosystem. responses provides clean HTTP mocking for testing API interactions.
**Alternatives considered**:
- unittest (standard library, but less feature-rich)
- httpretty (HTTP mocking, but less maintained)
- mock (manual mocking, more complex setup)

### Logging Approach
**Decision**: Python standard logging with structured output
**Rationale**: Standard library provides sufficient capabilities for CLI logging needs. Structured logging helps with debugging API interactions.
**Alternatives considered**:
- loguru (simpler API, but additional dependency)
- structlog (excellent structured logging, but heavier)
- print statements (insufficient for debugging complex workflows)

## SNUTT API Integration Patterns

### Authentication Flow
**Decision**: Session-based authentication with header injection
**Rationale**: Use requests.Session to automatically include x-access-apikey and x-access-token headers in all requests. This ensures consistent authentication across all API calls.

### Error Handling Strategy
**Decision**: Custom exception hierarchy for API errors
**Rationale**: Different types of failures (network, authentication, validation, business logic) require different handling. Custom exceptions provide clear error categorization.

### Time Format Conversion
**Decision**: Central time conversion utility
**Rationale**: All time conversions (relative minutes → KST → day-of-week + minutes-from-midnight) should be handled in one place to ensure consistency and testability.

## Performance Considerations

### Response Time Optimization
**Decision**: Implement request timeouts and connection pooling
**Rationale**: Ensure responsive CLI experience with appropriate timeouts. Connection pooling through requests.Session improves performance for multiple API calls.

### Memory Management
**Decision**: Minimal in-memory data retention
**Rationale**: CLI tool should have low memory footprint. Only keep necessary data in memory during workflow execution.

## Security Considerations

### Credential Storage
**Decision**: YAML file with restrictive file permissions (600)
**Rationale**: Local file storage with OS-level access control. Warn users about credential security in documentation.

### Input Sanitization
**Decision**: Pydantic validation for all user inputs
**Rationale**: Prevent injection attacks and ensure data integrity through comprehensive input validation.

## Development Workflow

### Code Organization
**Decision**: Clean architecture with separated concerns
**Rationale**: Models, services, and CLI layers should be independently testable. Each component has single responsibility.

### Documentation Strategy
**Decision**: Docstrings for all public interfaces, README for user guidance
**Rationale**: Code documentation for maintainability, user documentation for adoption.