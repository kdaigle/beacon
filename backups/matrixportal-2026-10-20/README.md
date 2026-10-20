# Matrix Portal M4 backup - 2026-10-20

Pre-update backup of the Adafruit Matrix Portal M4 connected as `CIRCUITPY`.
The 63 original files in `CIRCUITPY/` are unchanged, byte-for-byte copies of the
application, installed libraries, device `.gitignore`, and SD placeholder.
`settings.toml.example` is an additional credential-free configuration template.
`device-files.sha256.json` records the original files' SHA-256 hashes.

## Recorded versions

| Component | Version |
| --- | --- |
| Board | Adafruit Matrix Portal M4, SAMD51J19 |
| Display configuration | 64 x 32, 180-degree rotation |
| CircuitPython | 10.0.3, built 2025-10-17 |
| ESP32/AirLift firmware | 1.2.2 |
| MatrixPortal library | 3.2.9 |
| PortalBase library | 3.4.0 |
| ESP32SPI library | 9.0.3 |
| Requests library | 4.1.13 |

This is a filesystem backup, not a firmware image or a dump of the ESP32 flash.
The compiled `.mpy` libraries should be restored with the original CircuitPython
version; do not assume compatibility with a different major version.

## Private files and exclusions

A separate, complete local backup preserves all 143 files read from the device,
including the original `settings.toml`, `boot_out.txt`, and filesystem metadata.
That private backup is outside this repository.

Wi-Fi credentials are deliberately not committed. The public backup also omits
the board's unique-ID boot log, macOS `._*` sidecars, `.Trashes`, `.fseventsd`,
and Windows `System Volume Information`. These are not required to run the app.
The repository's `.gitignore` excludes real `settings.toml` and `secrets.py` files.

## Restore after the firmware update

1. Complete the ESP32/AirLift update using
   [Adafruit's Matrix Portal M4 instructions](https://learn.adafruit.com/upgrading-esp32-firmware/upgrade-all-in-one-esp32-airlift-firmware).
2. Reinstall CircuitPython 10.0.3 for the
   [Matrix Portal M4](https://circuitpython.org/board/matrixportal_m4/)
   if the update replaced it with passthrough firmware.
3. Restore the original `settings.toml` from the private local backup to the root
   of `CIRCUITPY`. Alternatively, copy `CIRCUITPY/settings.toml.example` to the
   device as `settings.toml` and fill in the Wi-Fi credentials.
4. Copy `CIRCUITPY/lib/`, `CIRCUITPY/sd/`, and `CIRCUITPY/.gitignore` to the
   corresponding locations on the device. Copy `CIRCUITPY/code.py` last, to the
   device root, so the application reloads after its dependencies are present.
5. Safely eject the drive and restart the board. The application should retrieve
   the repository list from `kdaigle/beacon` on branch `main`, file `stars`.

## Known pre-update failure

The application boots and connects to Wi-Fi, but opening its GitHub HTTPS
connection fails with `BrokenPipeError: Expected 01 but got 00`. Plain HTTP and
an Adafruit HTTPS endpoint succeeded from the same board; the exact cause of the
GitHub-specific connection failure has not been confirmed.

The code catches the download failure as an empty repository list, draws
`No repos` and `found` at the same coordinates, and sleeps indefinitely without
retrying. Those application behaviors are intentionally unchanged in this backup.
An ESP32 firmware update alone does not correct the overlapping error screen or
add retries.

## Third-party libraries

`licenses/` preserves the upstream license notices for the bundled Adafruit
libraries: Bitmap_Font, Debouncer, Display_Text, ESP32SPI, ImageLoad, AdafruitIO,
MatrixPortal, MiniMQTT, NeoPixel, PortalBase, Requests, and Ticks. Each component
comes from the corresponding `adafruit/Adafruit_CircuitPython_*` repository;
the IO component's repository suffix is `AdafruitIO`.
