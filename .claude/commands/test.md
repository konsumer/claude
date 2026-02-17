# Test Command

## Description
Run tests for the project using the appropriate test framework based on project type.

## Usage
```
/test [options]
```

## Behavior

### Auto-detect Project Type

**Node.js/JavaScript:**
- Use `node --test` for projects with native Node.js tests
- Use `npm test` if package.json has a test script
- Look for test files matching: `*.test.js`, `*.spec.js`, `**/__tests__/*.js`

**Bun:**
- Use `bun test` for TypeScript/Bun projects
- Look for test files matching: `*.test.ts`, `*.spec.ts`

**Python:**
- Use `uv run pytest` for projects with pytest
- Use `python -m unittest` as fallback
- Look for test files matching: `test_*.py`, `*_test.py`

**Other:**
- Check for common test runners in package.json or pyproject.toml
- Suggest appropriate test framework if none detected

## Test Principles

### 1. Run Tests Before Major Changes
- Always run existing tests before refactoring
- Ensure baseline functionality works
- Catch regressions early

### 2. Write Tests for New Features
- Add tests for new functionality
- Cover edge cases and error conditions
- Keep tests simple and focused

### 3. Fast Feedback
- Run relevant tests frequently during development
- Use watch mode when available
- Run full suite before committing

### 4. Test Structure
- **Node.js:** Use built-in `node:test` runner when possible (no dependencies)
- **Python:** Prefer pytest for clarity and features
- Keep test files next to source or in dedicated `tests/` directory
- Name test functions/methods descriptively

## Examples

### Node.js Test Pattern
```javascript
import { test } from 'node:test'
import assert from 'node:assert'

test('should do something', () => {
  const result = myFunction()
  assert.strictEqual(result, expected)
})
```

### Python Test Pattern
```python
import pytest

def test_should_do_something():
    result = my_function()
    assert result == expected
```

### Bun Test Pattern
```typescript
import { test, expect } from 'bun:test'

test('should do something', () => {
  const result = myFunction()
  expect(result).toBe(expected)
})
```

## Workflow

1. **Detect project type** by checking for package.json, pyproject.toml, etc.
2. **Find test command** from project configuration
3. **Run tests** and report results
4. **On failure:** Show relevant error output and suggest fixes
5. **On success:** Confirm all tests passed
