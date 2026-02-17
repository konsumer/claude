#include <stdio.h>
#include "project.h"

int main(int argc, char *argv[]) {
  printf("Hello from C project!\n");
  printf("Version: %s\n", get_version());
  return 0;
}
