# Debugging notes

## General checklist

- Reproduce the problem with the smallest possible example.
- Read the full error message and stack trace before changing code.
- Check recent changes (`git log -p`, `git diff`) when something suddenly breaks.
- Add temporary logging at boundaries (inputs, outputs, external calls), then remove it.
- Verify assumptions about data: print types, lengths, and a few sample values.

## Python

- `python -m pdb script.py` — step through with `n`, `s`, `p var`, `q`.
- `breakpoint()` drops into the debugger at that line.
- `traceback.print_exc()` shows the full traceback inside a caught exception.

## CSV / data issues

- Check encoding (`utf-8-sig` handles Excel BOM) and delimiter before parsing.
- Strip whitespace from headers; watch for duplicate or empty columns.
- Count rows before and after cleaning to catch silent data loss.
