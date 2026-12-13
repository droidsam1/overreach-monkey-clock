# Garmin watch development

The [watch epic](https://github.com/droidsam1/overreach-monkey-clock/issues/1) tracks this repository. Start with the Forerunner 265 hardware feasibility work.

## Build and verification

Record the Connect IQ SDK version, target and compiler command for each probe. Keep the SDK and developer signing key outside Git. Keep probes isolated under docs/research until they justify production code. Record compiler, simulator and physical device results separately. For hardware runs, record firmware and conditions, including sleep mode, phone connection and the backup alarm.

Keep watch behavior offline during the wake window. Keep personal sensor data and keys out of logs and committed fixtures. Use synthetic data for shared fixtures.

## Integration

Revisit the optional iOS transport after the standalone architecture decision. Keep iOS implementation in Overreach and version any exchange format shared by the two repositories.

## Workspace

Use [development setup](docs/development.md) to install and check the pinned SDK, then build the FR265 probe.
Read [coding standards](CODING_STANDARDS.md) before editing Monkey C.

- Use [connect-iq-build](.agents/skills/connect-iq-build/SKILL.md) for SDK setup or compiler diagnostics.
- Use [watch-probe](.agents/skills/watch-probe/SKILL.md) for experiments on Garmin hardware.
