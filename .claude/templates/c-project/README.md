# C Project

A C project template with CMake, modern dependency management, and StandardJS-inspired code style.

**Code Style:** StandardJS-inspired (2 spaces, no tabs, clean and consistent)

## Features

- 🏗️ CMake build system
- 📦 FetchContent for dependency management (no git submodules)
- 🎨 StandardJS-inspired code formatting via clang-format
- 📝 Self-documenting Makefile
- ✅ Test framework ready
- 🔧 IDE support (compile_commands.json)

## Requirements

- CMake 3.14+
- C11 compatible compiler (GCC, Clang, MSVC)
- clang-format (for code formatting)
- Make (optional, for convenience commands)

## Quick Start

```bash
# Show available commands
make help

# Build the project
make build

# Run the executable
make run

# Run tests
make test

# Format code
make fmt
```

## Available Make Targets

Run `make help` to see all available targets:

```
setup         Initial setup - create build directory
build         Build the project (release mode)
debug         Build with debug symbols
release       Build optimized release version
test          Build and run tests
run           Build and run the executable
fmt           Format code with clang-format
check         Check code formatting (dry-run)
clean         Remove build artifacts
install       Install the executable to system
compile_commands  Generate compile_commands.json for IDE support
watch         Watch for changes and rebuild (requires entr)
```

## Project Structure

```
├── CMakeLists.txt      # Main CMake configuration
├── Makefile            # Convenience wrapper with self-documenting targets
├── .clang-format       # Code style configuration
├── src/                # Source files
│   ├── main.c
│   └── project.c
├── include/            # Header files
│   └── project.h
└── tests/              # Test files
    ├── CMakeLists.txt
    └── test_example.c
```

## Adding Dependencies

Use CMake's FetchContent instead of git submodules:

```cmake
include(FetchContent)

FetchContent_Declare(
  libname
  GIT_REPOSITORY https://github.com/user/repo.git
  GIT_TAG v1.0.0
)
FetchContent_MakeAvailable(libname)

target_link_libraries(${PROJECT_NAME} PRIVATE libname)
```

### Example: Adding Unity Test Framework

Uncomment in `CMakeLists.txt`:

```cmake
FetchContent_Declare(
  unity
  GIT_REPOSITORY https://github.com/ThrowTheSwitch/Unity.git
  GIT_TAG v2.5.2
)
FetchContent_MakeAvailable(unity)
```

## Code Style

This project follows a StandardJS-inspired style for C:

- **2 space indentation** (no tabs)
- **No line length limit** (lines don't wrap unless necessary)
- **K&R brace style** (opening brace on same line)
- **Spaces around operators**
- **Consistent spacing**

Code is automatically formatted with clang-format:

```bash
# Format all code
make fmt

# Check formatting without changes
make check
```

## Building Manually

If you prefer to use CMake directly:

```bash
# Configure
cmake -B build -DCMAKE_BUILD_TYPE=Release

# Build
cmake --build build

# Run tests
cd build && ctest

# Install
cmake --install build
```

## IDE Setup

### VS Code

1. Install C/C++ extension
2. Generate compile commands: `make compile_commands`
3. VS Code will automatically use `.clang-format`

### CLion

1. Open project (CLion auto-detects CMake)
2. Enable clang-format: Settings → Editor → Code Style → C/C++ → Set from → .clang-format

## Development Workflow

```bash
# 1. Make changes to code
vim src/main.c

# 2. Format code
make fmt

# 3. Build
make build

# 4. Run tests
make test

# 5. Run
make run
```

## Watch Mode

Automatically rebuild on file changes (requires `entr`):

```bash
# Install entr (macOS)
brew install entr

# Install entr (Linux)
sudo apt-get install entr

# Watch for changes
make watch
```

## Testing

Add tests in `tests/` directory. Tests are built with CMake and run with `ctest`.

Example test structure:

```c
#include <assert.h>
#include "project.h"

void test_something(void) {
  assert(add(1, 1) == 2);
}

int main(void) {
  test_something();
  return 0;
}
```

Run with:

```bash
make test
```

## Common Issues

### clang-format not found

Install clang-format:

```bash
# macOS
brew install clang-format

# Ubuntu/Debian
sudo apt-get install clang-format

# Arch
sudo pacman -S clang
```

### Make not found (Windows)

Use CMake directly or install Make via chocolatey:

```powershell
choco install make
```
