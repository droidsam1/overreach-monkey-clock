# Coding standards

- Keep wake decisions deterministic and independent of the UI, storage and sensors. Pass time and measured
  inputs explicitly. Use synthetic fixtures to cover stale input, missed callbacks and repeat delivery.
- Keep background work bounded. Use only APIs available for the target device, app type and runtime
  context. Declare only the permissions the app uses. Check API references before changing a callback.
- Treat missing, stale or unsupported sensor data as explicit states. Keep overnight operation offline.
- Record SDK, target and compiler results for code changes. For device behavior, record firmware and
  observed results with the conditions needed to repeat them. Keep keys and personal logs out of Git.
