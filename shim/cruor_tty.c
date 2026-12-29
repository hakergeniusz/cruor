/* Tiny cross-platform stdout TTY probe for Cruor color auto-detection. */
#ifdef _WIN32
#include <io.h>
int cruor_stdout_is_tty(void) { return _isatty(1); }
#else
#include <unistd.h>
int cruor_stdout_is_tty(void) { return isatty(1); }
#endif
