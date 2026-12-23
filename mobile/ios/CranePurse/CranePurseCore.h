// CashCraft's engine (crates/ffi): one call, JSON in and JSON out. See docs/mobile.md.
#pragma once

// Runs one request. The answer is never null and goes back to cranepurse_free once.
char *cranepurse_call(const char *request);

void cranepurse_free(char *answer);
