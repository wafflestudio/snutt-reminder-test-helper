# Research: Dual Lecture Creation Mode Enhancement

**Date**: 2025-10-25
**Feature**: 002-2-post-tables

## Research Findings

### Python CLI Framework Selection
**Decision**: Use Click framework for CLI interface
**Rationale**:
- Provides clean command structure for dual mode selection
- Built-in parameter validation and help generation
- Easy integration with existing codebase
- Supports interactive prompts for mode selection

**Alternatives considered**:
- argparse: More verbose, less intuitive for interactive flows
- typer: Good but adds dependency overhead for this simple case

### Dual Mode Interface Pattern
**Decision**: Implement mode selection as CLI subcommands
**Rationale**:
- `cli lecture add-existing --lecture-id <id> --time-offset <offset>`
- `cli lecture add-custom --name <name> --start-time <time> --duration <minutes>`
- Clear separation of concerns between modes
- Follows CLI best practices for distinct operations

**Alternatives considered**:
- Interactive prompts: Less scriptable, harder to automate
- Single command with flags: Confusing parameter combinations

### API Integration Strategy
**Decision**: Extend existing HTTP client with new endpoints
**Rationale**:
- Reuse authentication and error handling from existing code
- POST /tables/{timetableId}/lecture/{lectureId} for existing lectures
- POST /tables/{timetableId}/lecture for custom lectures
- PUT /tables/{timetableId}/lecture/{timetableLectureId} for time modification

**Alternatives considered**:
- Separate API client: Duplicates authentication logic
- Direct requests without abstraction: Harder to test and maintain

### Data Validation Approach
**Decision**: Use Pydantic models for request/response validation
**Rationale**:
- Type safety for API payloads
- Clear error messages for invalid input
- Consistent with existing codebase patterns
- Easy to extend for future API changes

**Alternatives considered**:
- Manual validation: Error-prone, inconsistent
- JSON Schema: More complex setup, less pythonic

### Error Handling Strategy
**Decision**: Let API errors bubble up with user-friendly messages
**Rationale**:
- Lecture ID validation handled by API attempt-and-error approach
- Time conflict resolution delegated to API error responses
- Consistent with clarified requirements (no custom conflict handling)

**Alternatives considered**:
- Pre-validation: Requires duplicate validation logic
- Silent failure handling: Poor user experience

## Implementation Patterns

### CLI Command Structure
```
cli lecture add-existing <lecture-id> [--time-offset <minutes>] [--timetable-id <id>]
cli lecture add-custom <name> <start-time> [--duration <minutes>] [--timetable-id <id>]
```

### API Workflow
1. Existing lecture: POST + PUT for time modification
2. Custom lecture: Single POST with all details
3. Authentication via existing bearer token mechanism
4. Error handling with clear user feedback

### Testing Strategy
- Unit tests for CLI command parsing
- Integration tests for API workflows
- Contract tests for both API endpoints
- Mock API responses for error scenarios