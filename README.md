# Hamming Code Trainer

Generate an even-parity Hamming (7,4) codeword, introduce a single-bit error, and inspect the correction syndrome.

![Sample run from Hamming Code Trainer](docs/demo.webp)

## Run

Install Node.js 22 or newer. Run these commands from the repository root.

```sh
node app.mjs sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Use a four-character dataBits string with optional flip position 1 through 7, or a seven-character received string. The decoder assumes at most one bit is wrong.

Set `extended` to true to add an eighth, overall even-parity bit. This mode accepts eight received bits, or a flip at positions 1 through 8 when encoding. It reports the overall parity and whether a single bit was corrected or a two-bit error was detected. For a detected two-bit error, the corrected word and decoded data are null. The extended decoder assumes at most two changed bits.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
