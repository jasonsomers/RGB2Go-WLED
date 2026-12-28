# RGB2Go WLED firmware

Source for RGB2Go firmware based on [WLED v16.1.0](https://github.com/wled/WLED/releases/tag/v16.1.0), licensed under the EUPL v1.2 or later. See [LICENSE](LICENSE) for the notices and terms. Version-specific source and binaries are available through the [RGB2Go releases](https://github.com/jasonsomers/RGB2Go-WLED/releases).

Use the [RGB2Go web flasher](https://jasonsomers.github.io/wled-flasher/) for USB installation. Older versions remain separately selectable. Before upgrading, back up configuration and presets. A clean install erases them; for an in-place update, leave Clean install unchecked and select the exact controller and variant.

## Product customizations

- RGB2Go board targets and welcome-page branding.
- Standard non-DMX LED controller builds default to 100 pixels per output; Matrix2Go keeps its own factory geometry, presets, and boot clock.
- OLED builds use the RGB2Go splash and a one-hour screen timeout.
- RGB2Go Ethernet builds retain the one-second startup delay. The default AP policy is always on.
- Audio-reactive defaults: decay `80`, I2S pins `25/26/27`. The Tetra2Go Line-In development target retains its separate MCLK configuration and sample scaling.
- Solo2Go and Tetra2Go IR use GPIO4; Octa2Go IR uses GPIO17. The Tetra2Go IR build defaults to the WLED 44-key remote and reboots after changes to the LED output configuration. GPIO and remote type defaults do not overwrite saved settings on an in-place update.

## Building

```bash
npm ci
npm run build
npm test
pio run -e <environment>
```

See `platformio_override.ini` for the available environments and [manual GitHub Actions builds](docs/rgb2go/github-actions-builds.md) for build sets and artifact locations. The Line-In target is for testing; it is not in the public flasher catalog.
