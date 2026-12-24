            # The Drift Between Rings — Game Design & Architecture Spec

            - **Era & Setting**: Year 812 Post-Launch — Generation Habitat Ring Ouroboros-9
            - **Genre**: Stylized 3D Open-Zone Narrative RPG + Social Life-Simulation & Mystery Exploration (Android-First)
            - **Engine**: [Chronicle Engine](https://github.com/Filip01011010/chronicle-engine) `v0.1.0` (Zero-Dep Rust 5-Layer World-Graph Core + Godot 4.7.2-stable GL Compatibility)
            - **Android Package**: `com.chronicleengine.driftrings`

            ## Core Pillars
            - **Dual-Rhythm Mobile Play**: Rewarding both 5-minute daily check-ins (NPC chats, time-slot errands, rumor ripples, quick-save anywhere) and 30-minute deep dives (zone exploration, multi-clue lore mysteries, faction crises).
            - **Ethical Monetization**: Zero forced interstitials, zero pay-to-win, zero energy walls; strictly optional rewarded convenience ads capped at 2/day + cheap **\$1.99–\$2.99 Remove Ads Forever** IAP + future full Region Expansion Chapters.
            - **Visual Identity**: High-contrast sci-fi: warm curving pastoral agricultural valleys contrasted against sterile titanium Spine cloisters and starlit rusted zero-G catwalks.
            - **Theme-Specific Choices**: Shared life-support dilemmas (rerouting water/power/coolant across incompatible civilizations) and deciding whether to shatter founding myths.

            ## World-Graph Configuration (`world/world.json`)
            - **Custom Multi-Axis Social Stats**: `solidarity, trust, tech_literacy, fear, loyalty`
            - **Enabled Tier-3 Mechanics Modules**: `Mod_Bulkhead_Traversal, Mod_ZeroG_Tether, Mod_Ship_Systems, Mod_Hazard_Survival`
            - **Starter Cast**:
            - **Preceptor Orin** (`preceptor_orin`) — *High Maintenance Monk* (spine_monks): Serene keeper of the Fusion Spine who understands far more physics than he admits in sermons.
- **Yeoman Bren** (`yeoman_bren`) — *Valley Irrigation Steward* (valley_yeomen): Stubborn agrarian leader trying to keep terraced crops alive through mysterious pressure drops.
- **Nyx of the Tether** (`hull_queen_nyx`) — *Outer-Hull Scavenger Lead* (hull_scavengers): Sharp zero-G navigator who reads star-drift through cracked visor glass.

            ## Signature Silent Lore-Triggered Quests (Zero Dialogue Required)
            - **Blackout Calibration: Tram 01** (`silent_founder_tram`, lore `founder_tram_protocol`): Matching the faded hull placard, you cut Valley Sunlamp #3 during Dusk Calibration. Behind the granary sacks, an eight-hundred-year-old bulkhead hisses open—Founder Tram 01 glides to a halt with its cabin lights glowing!

            ## Seeded Dormant Plot Twist
            - **Landfall After Eight Centuries** (`twist_braking_pact`, hidden edge `preceptor_orin -> hull_queen_nyx`): A blue-green horizon fills the Outer Hull viewport! Preceptor Orin and Scavenger Queen Nyx were never enemies—they have been secretly braking Ouroboros-9 together for thirty years to bring all three rings home to a new world.

            ## Next Production Milestones
            1. Build 3D curved Sun-Valley Agrarian Ring, Fusion Spine Sanctum, Outer Hull Zero-G Catwalk, and Founder Tram Station.
2. Implement Ship Resource Pressure & Valve Routing (`ModShipSystems`) and Zero-G Tether traversal (`ModZeroGTether`).
3. Expand cast across all 3 rings so resource diversions trigger visible architectural & lighting changes across rings.
4. Author 8+ engineering-manual-as-myth silent triggers uncovering the Founders' true mission.
