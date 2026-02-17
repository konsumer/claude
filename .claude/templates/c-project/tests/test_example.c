#include <assert.h>
#include <stdio.h>
#include "project.h"

void test_add(void) {
  assert(add(2, 3) == 5);
  assert(add(-1, 1) == 0);
  assert(add(0, 0) == 0);
  printf("✓ test_add passed\n");
}

void test_version(void) {
  const char *version = get_version();
  assert(version != NULL);
  printf("✓ test_version passed (version: %s)\n", version);
}

int main(void) {
  printf("Running tests...\n\n");
  test_add();
  test_version();
  printf("\n✓ All tests passed!\n");
  return 0;
}
