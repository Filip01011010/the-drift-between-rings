#!/usr/bin/env python3
"""Builds the full expanded world/world.json and world/items_and_transport.json deterministically."""

import json
from pathlib import Path

from world_part_manifest_lore import build_lore, build_manifest
from world_part_social_dialogues import build_dialogues, build_social
from world_part_quests_twists import (
    build_plot_twists,
    build_silent_triggers,
    build_storylets,
    build_world_state,
)
from world_part_items_transport import build_items_and_transport
from world_part_expansion_lore_social import (
    expand_dialogues,
    expand_lore,
    expand_manifest,
    expand_social,
)
from world_part_expansion_quests_items import (
    expand_items_and_transport,
    expand_plot_twists,
    expand_silent_triggers,
    expand_storylets,
    expand_world_state,
)


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    world_dir = repo_root / "world"
    world_dir.mkdir(parents=True, exist_ok=True)

    manifest = build_manifest()
    lore = build_lore()
    world_state = build_world_state()
    social = build_social()
    dialogues = build_dialogues()
    silent_triggers = build_silent_triggers()
    storylets = build_storylets()
    plot_twists = build_plot_twists()

    # Apply Full Lore, Social, Quest, Silent Trigger, Twist & Ripple Expansions
    expand_manifest(manifest)
    expand_lore(lore)
    expand_social(social)
    expand_dialogues(dialogues)
    expand_world_state(world_state)
    expand_silent_triggers(silent_triggers)
    expand_plot_twists(plot_twists)
    expand_storylets(storylets)

    world_cartridge = {
        "manifest": manifest,
        "lore": lore,
        "world_state": world_state,
        "social": social,
        "dialogues": dialogues,
        "silent_triggers": silent_triggers,
        "storylets": storylets,
        "plot_twists": plot_twists,
    }

    world_path = world_dir / "world.json"
    world_path.write_text(json.dumps(world_cartridge, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    aux_catalog = build_items_and_transport()
    expand_items_and_transport(aux_catalog)
    aux_path = world_dir / "items_and_transport.json"
    aux_path.write_text(json.dumps(aux_catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"Built {world_path.name}: "
        f"{len(manifest['locations'])} locations, "
        f"{len(manifest['factions'])} factions, "
        f"{len(manifest['world_vars'])} world_vars, "
        f"{len(world_state['ripple_rules'])} ripple_rules, "
        f"{len(lore['nodes'])} lore nodes, "
        f"{len(lore['edges'])} lore edges, "
        f"{len(social['npcs'])} NPCs, "
        f"{len(social['relations'])} relations, "
        f"{len(dialogues)} dialogues, "
        f"{len(silent_triggers)} silent triggers, "
        f"{len(storylets)} storylets, "
        f"{len(plot_twists)} plot twists."
    )
    print(
        f"Built {aux_path.name}: "
        f"{len(aux_catalog['items'])} interactive items, "
        f"{len(aux_catalog['crafting_recipes'])} recipes, "
        f"{len(aux_catalog['transport_modes'])} transportation modes."
    )


if __name__ == "__main__":
    main()
