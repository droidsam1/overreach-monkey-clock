# Overreach Monkey Clock

Standalone Garmin Connect IQ research and development for an offline wake companion. First target: Forerunner 265.

Start with the [capability matrix and probe](docs/research/garmin-wake-s02-capabilities.md), the [prior art audit](docs/research/garmin-wake-prior-art.md) and the [sleep evidence review](docs/research/garmin-wake-s11-sleep-circadian-evidence.md).

First milestone: compile and sideload an isolated probe, then record real watch results for background callbacks and alerts. Use the SDK version recorded in the capability matrix and keep an independent native backup alarm during experiments. Record SDK, firmware, commands, observations and limitations. Keep developer keys, binaries and personal sensor logs out of Git.

The [Overreach iOS app](https://github.com/droidsam1/overreach) owns its existing Garmin data import and iOS features. Revisit optional integration after the standalone watch feasibility milestone.

## Development workspace

Open this folder in VS Code to run the Connect IQ setup check. See [development setup](docs/development.md)
for installing the pinned SDK, configuring the local signing key and building for the Forerunner 265.
