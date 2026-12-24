# The Drift Between Rings

> Cross locked bulkheads between feudal agrarian valleys, reactor-monk cloisters, and zero-G hull scavengers.

**Era**: Year 812 Post-Launch — Generation Habitat Ring Ouroboros-9  
**Powered by**: [Chronicle Engine](https://github.com/Filip01011010/chronicle-engine) (`v0.1.0` — Rust 5-Layer World-Graph Core + Godot 4.7.2-stable Android 3D)

## Quick Start
```bash
# Run live Godot 4.7.2 + Native Rust GDExtension tests
godot --headless --path . -s res://tests/run_game_tests.gd

# Export signed Android APK (arm64-v8a & armeabi-v7a with embedded Rust core)
godot --headless --path . --export-debug "Android" build/the-drift-between-rings-debug.apk

# Pull a newer Chronicle Engine release when ready
./scripts/update_chronicle_engine.sh v0.2.0
```

See [`GAME_DESIGN.md`](GAME_DESIGN.md) for the full design spec and [`HANDOFF.md`](HANDOFF.md) for active milestones.
