# The Drift Between Rings

> Cross locked bulkheads between feudal agrarian valleys, reactor-monk cloisters, and zero-G hull scavengers.

**Era**: Year 812 Post-Launch — Generation Habitat Ring *Ouroboros-9*  
**Content Scope**: 6 Acts + Epilogue (75–100+ hours), 16 Animated 3D Zones, 113 Canonical Lore Nodes, 85 Lore Edges, 24 Scheduled NPCs, 52 Social Relations, 38 Multi-Node Dialogues, 16 Hidden Lore-Triggered Silent Quests, 8 Dormant Plot Twists, 50 Storylets, 22 Multi-Day World Ripples, 6 Transportation Modes, 48 Interactive Items, and 14 Workbench Crafting Recipes.  
**Powered by**: [Chronicle Engine](https://github.com/Filip01011010/chronicle-engine) (`v0.1.0` — Rust 5-Layer World-Graph Core + Godot 4.7.2-stable Android 3D)

## Quick Start
```bash
# Regenerate world/world.json and world/items_and_transport.json deterministically
python3 scripts/tools/build_world_cartridge.py

# Run live Godot 4.7.2 + Native Rust GDExtension 16-part test suite
godot --headless --path . -s res://tests/run_game_tests.gd

# Export signed Android APK (arm64-v8a & armeabi-v7a with embedded Rust core)
godot --headless --path . --export-debug "Android" build/the-drift-between-rings-debug.apk

# Pull a newer Chronicle Engine release when ready
./scripts/update_chronicle_engine.sh v0.2.0
```

See [`docs/LORE_BIBLE.md`](docs/LORE_BIBLE.md), [`docs/CONTENT_BLUEPRINT_70H.md`](docs/CONTENT_BLUEPRINT_70H.md), [`GAME_DESIGN.md`](GAME_DESIGN.md), and [`HANDOFF.md`](HANDOFF.md) for full lore and architecture documentation.
