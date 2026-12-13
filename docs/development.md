# Develop for Connect IQ

1. Install Python 3 and Java, then install [Garmin SDK Manager](https://developer.garmin.com/connect-iq/sdk/).
   Complete Garmin's first setup and install the SDK and Forerunner 265 device definition listed in
   [connect-iq.json](../connect-iq.json). Select that SDK in SDK Manager for use by the editor.
2. Open the repository folder in VS Code and install the recommended Garmin Monkey C extension.
   Allow automatic tasks to run the SDK check on folder open. In any editor, run
   `py -3 scripts/ciq.py setup` on Windows or `python3 scripts/ciq.py setup` on macOS and Linux.
   In Codex on Windows, select the checked-in Garmin Connect IQ local environment for new worktrees.
   The command uses the local SDK Manager installation without changing its active SDK selection.
   Set `CIQ_SDK` to an absolute SDK directory to override discovery. SDK installation and Garmin login
   are one-time steps on each host.
3. Generate a developer key using **Monkey C: Generate a developer key**. Store it outside the checkout
   and set `CIQ_DEVELOPER_KEY` to its absolute path in your user environment. Restart the editor after
   updating its environment. Run the default VS Code build task or use the setup command with `build`
   in place of `setup`. The output is `build/WakeProbe.prg`.
4. Run the probe in the simulator for smoke checks. For hardware results, follow the
   [capability matrix procedure](research/garmin-wake-s02-capabilities.md).

GitHub Actions runs repository checks without an SDK. Build locally for Monkey C changes and record the
result in the PR. Treat a clean static check, compiler acceptance, simulator behavior and real watch
observations as distinct evidence. The research probe still needs its first actual compile and watch run.
