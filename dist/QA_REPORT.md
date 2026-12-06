# ATM-11 0.16.0-beta Traditional Chinese (`zh_tw`) QA Report (Gate 1)

- **Generated**: 2026-12-06 06:11:06 UTC
- **Gate 1 Verdict**: **PASS**
- **Resource Pack**: `ATM11-zh_tw-ResourcePack.zip` (3,292,248 bytes, 267 namespaces, 129,039 keys)
- **pack.mcmeta**: `{"pack": {"description": "All the Mods 11 (ATM11 0.16.0-beta) 繁體中文漢化資源包 (zh_tw)", "min_format": 84, "max_format": [99, 0]}}` | `pack.png`: `True`

## 1. Gate 1 Summary Thresholds

| Check | Result | Target | Status |
| --- | --- | --- | --- |
| Overall Mod Coverage (all 265 namespaces, 128,691 keys) | **128,689 / 128,691 (100.00%)** | Informational | INFO |
| Overall Non-Chisel Mod Coverage (90,683 keys) | **90,681 / 90,683 (100.00%)** | >= 98.0% | **PASS** |
| Chisel Coverage (38,008 keys) | **38,008 / 38,008 (100.00%)** | >= 95.0% | **PASS** |
| FTB Quests (`.json5`) | **75/75 files, 9,607/9,607 keys** | 75/75 (100.0%) | **PASS** |
| In-Game Guidebooks (Patchouli / GuideME) | **32 namespaces: 1192 Patchouli `.json` + 336 GuideME `.md` (+0 other)** | 0 errors | **PASS** |
| KubeGroovy Static Lang | **173/173 keys (4/4 namespaces)** | 100.0% | **PASS** |
| JSON / JSON5 / Guidebook Syntax Errors | **0** | 0 | **PASS** |
| Empty / Corrupted (`U+FFFD`) Values | **0 empty / 0 corrupt** | 0 | **PASS** |
| Real Placeholder Mismatches | **0** | 0 | **PASS** |
| Simplified Chinese Leaks (Non-Big5 `s2t`) | **0 mod / 0 quest / 0 guidebook** | 0 | **PASS** |

## 2. Core High-Frequency Mods (Target: 100.0%)

| Namespace | Covered / Total | Coverage | Status |
| --- | --- | --- | --- |
| `jei` | 649 / 649 | 100.00% | **PASS** |
| `ftbquests` | 766 / 766 | 100.00% | **PASS** |
| `ftbchunks` | 354 / 354 | 100.00% | **PASS** |
| `ftblibrary` | 116 / 116 | 100.00% | **PASS** |
| `framedblocks` | 681 / 681 | 100.00% | **PASS** |
| `atmcompat` | — | — | N/A (not in pack) |
| `ae2` | 1,019 / 1,019 | 100.00% | **PASS** |
| `allthemodium` | 396 / 396 | 100.00% | **PASS** |
| `apotheosis` | 802 / 802 | 100.00% | **PASS** |
| `mekanism` | — | — | N/A (not in pack) |

## 3. Untranslated English Sentence Leak Detector (`zh_tw == en_us`, >15 chars, >=3 words)

- **Mod Resource Pack English-identical sentences**: **1749**
- **FTB Quests English-identical sentences**: **1**

Top mod namespaces with English-identical sentences:
- `refinedstorage`: 391
- `mahoutsukai`: 288
- `oritech`: 223
- `sodium-extra`: 179
- `journeymap`: 113
- `lootr`: 112
- `the_bumblezone`: 103
- `advanced_ae`: 65
- `enderio`: 65
- `integrateddynamics`: 63
- `productivefarming`: 39
- `modularrouters`: 21
- `quarryplus`: 13
- `refinedstorage_quartz_arsenal`: 12
- `refinedtypes`: 9

Sample mod entries (up to 15):
- `advanced_ae` `emi.text.advanced_ae.AdvPatternProviderEmiDesc`: `Created by upgrading an Advanced Pattern Provider with a capacity upgrade`
- `advanced_ae` `emi.text.advanced_ae.ShatteredSingularityDescription`: `This item is produced by chemical reaction in the reaction chamber and has several applications in q`
- `advanced_ae` `gui.advanced_ae.ItemNotCraftable`: `No patterns available for Pick-Crafting the current target.`
- `advanced_ae` `gui.advanced_ae.NoAvailableTarget`: `No suitable target available for Pick-Craft.`
- `advanced_ae` `gui.advanced_ae.SetAmountButtonHint`: `Middle click to set the amount to keep in stock`
- `advanced_ae` `gui.advanced_ae.UpgradeNotEnabledMessage`: `%s is not enabled.`
- `advanced_ae` `gui.advanced_ae.UpgradeNotInstalledMessage`: `%s is not installed.`
- `advanced_ae` `gui.tooltips.advanced_ae.AcceleratorThreads`: `Provides %d co-processing threads per block.`
- `advanced_ae` `gui.tooltips.advanced_ae.AnyButton`: `Target the face adjacent to the adv. pattern provider`
- `advanced_ae` `gui.tooltips.advanced_ae.AttackSpeedTooltip`: `Boosts the user's attack speed by %s.`
- `advanced_ae` `gui.tooltips.advanced_ae.AutoFeedTooltip`: `Configurable to auto-feed the user with food from the ME system.`
- `advanced_ae` `gui.tooltips.advanced_ae.AutoStockTooltip`: `Configurable to regulate an exact amount of items to be in the user's inventory.`
- `advanced_ae` `gui.tooltips.advanced_ae.CamoTooltip`: `Toggles the visibility of the upgraded armor piece.`
- `advanced_ae` `gui.tooltips.advanced_ae.ClearFluidButtonHint`: `Flush the remaining fluid from the machine.`
- `advanced_ae` `gui.tooltips.advanced_ae.ClearSidesButtonHint`: `Disable output from all sides of the machine.`

Sample FTB Quests entries (up to 15):
- `chapters\applied_energistics_2.json5` `quest.51236544BFEF487B.quest_subtitle`: `'COMIC #42: shearching 4 bobby [Fischer]'`

## 4. Remaining Non-Chisel Mod Gaps

| Namespace | Missing | Covered / Total |
| --- | --- | --- |
| `oritech` | 2 | 1,407 / 1,409 |

