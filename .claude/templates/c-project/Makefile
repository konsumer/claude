.PHONY: help build clean test run debug release fmt check install

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
NC := \033[0m

# Default target shows help
.DEFAULT_GOAL := help

help: ## Show this help message
	@echo "$(BLUE)Available targets:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(GREEN)%-15s$(NC) %s\n", $$1, $$2}'

setup: ## Initial setup - create build directory
	@echo "$(YELLOW)Setting up build directory...$(NC)"
	@mkdir -p build

build: setup ## Build the project (release mode)
	@echo "$(YELLOW)Building project...$(NC)"
	@cd build && cmake .. && cmake --build .

debug: setup ## Build with debug symbols
	@echo "$(YELLOW)Building debug version...$(NC)"
	@cd build && cmake -DCMAKE_BUILD_TYPE=Debug .. && cmake --build .

release: setup ## Build optimized release version
	@echo "$(YELLOW)Building release version...$(NC)"
	@cd build && cmake -DCMAKE_BUILD_TYPE=Release .. && cmake --build .

test: setup ## Build and run tests
	@echo "$(YELLOW)Building and running tests...$(NC)"
	@cd build && cmake -DBUILD_TESTS=ON .. && cmake --build . && ctest --output-on-failure

run: build ## Build and run the executable
	@echo "$(YELLOW)Running project...$(NC)"
	@./build/project-name

fmt: ## Format code with clang-format
	@echo "$(YELLOW)Formatting code...$(NC)"
	@find src include tests -type f \( -name '*.c' -o -name '*.h' \) -exec clang-format -i {} +
	@echo "$(GREEN)Code formatted!$(NC)"

check: ## Check code formatting (dry-run)
	@echo "$(YELLOW)Checking code formatting...$(NC)"
	@find src include tests -type f \( -name '*.c' -o -name '*.h' \) -exec clang-format --dry-run --Werror {} +

clean: ## Remove build artifacts
	@echo "$(YELLOW)Cleaning build directory...$(NC)"
	@rm -rf build
	@echo "$(GREEN)Clean complete!$(NC)"

install: release ## Install the executable to system
	@echo "$(YELLOW)Installing...$(NC)"
	@cd build && sudo cmake --install .

# Additional helpful targets

compile_commands: setup ## Generate compile_commands.json for IDE support
	@echo "$(YELLOW)Generating compile commands...$(NC)"
	@cd build && cmake -DCMAKE_EXPORT_COMPILE_COMMANDS=ON ..
	@ln -sf build/compile_commands.json .

watch: ## Watch for changes and rebuild (requires entr)
	@echo "$(YELLOW)Watching for changes...$(NC)"
	@find src include -type f \( -name '*.c' -o -name '*.h' \) | entr -c make build

.SILENT: help
