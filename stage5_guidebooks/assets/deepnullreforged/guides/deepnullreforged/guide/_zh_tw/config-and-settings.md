---
navigation:
  title: "配置和設定"
  icon: deepnullreforged:upgrade_core
  position: 6
---

# 配置和設定

DeepNull Reforged 公開了客戶端、通用和服務端配置組，以便玩家和模組包作者調整生活質量行為和平衡性。

## 配置範圍

- 客戶端：視覺選項、HUD 行為、控制偏好和本地整合提示
- 普通：寫入新建立的 Null 的預設值
- 伺服器端：遊戲玩法開關、升級啟用標誌以及等級平衡數值

## 客戶端設定

| 設定 | 它的作用 |
| --- | --- |
| `showHud` | 啟用手持 Null 的 HUD 覆蓋層。 |
| `hudOffsetX` / `hudOffsetY` | 在螢幕上水平或垂直移動 HUD。 |
| `hudBackgroundOpacity` | 更改 HUD 背景透明度。 |
| `hudDisplayMs` | 控制 HUD 在更改後保持可見的時長。 |
| `enableShiftScrollSelection` | 允許 `Shift + Scroll` 以迴圈選定的 DeepNull 欄位或 DampNull 蓄水槽。 |
| `invertDampNullInteraction` | 使 DampNull 的行為類似通用機械儲罐：右鍵點選開啟 GUI，而 `Shift + Right Click` 處理流體互動。 |
| `enableUpdateChecker` | 啟用更新檢查訊息，該訊息連結到模組下載頁面。 |
| `showGuideMeHint` | 當安裝了 GuideME 時顯示 GuideME 工具提示。 |
| `animateDockedNulls` | 啟用停靠懸停和旋轉渲染動畫。 |
| `showFullDeepNullCounts` | 在 DeepNull GUI 中顯示完整的儲存數值，而不是緊湊顯示 `1.9K` / `2M` 風格數值。 |

## 通用預設值

| 設定 | 它的作用 |
| --- | --- |
| `defaultTransferLocked` | 設定新建立的 Null 的初始傳輸鎖定狀態。 |
| `defaultAutoPickupEnabled` | 設定新 DeepNull 的初始自動拾取狀態。 |
| `defaultAutoFeedingEnabled` | 設定安裝該升級時的初始自動餵食狀態。 |
| `defaultAutoSmeltingEnabled` | 設定安裝該升級時的初始自動燒煉狀態。 |
| `defaultStoneworksAmount` | 設定新 DeepNull 的初始造石加工機監視值。 |

## 伺服器功能開關

| 設定 | 它的作用 |
| --- | --- |
| `disableTagMatching` | 關閉 DeepNull 過濾器的礦物詞典匹配。 |
| `tagBlacklist` | 阻止特定標籤用於標籤匹配。 |
| `tagWhitelist` | 如果已填充，則僅允許列出的標籤用於標籤匹配。 |
| `enableAutoPickup` | 全域性啟用或禁用自動拾取到匹配的 DeepNull 中。 |
| `enableAutoFeeding` | 啟用或禁用自動餵食行為。 |
| `enableAutoSmelting` | 啟用或禁用自動燒煉行為。 |
| `enableCompression` | 啟用或禁用基礎和高階壓縮行為。 |
| `enableStoneworks` | 啟用或禁用造石加工。 |
| `enableStoneGenerator` | 啟用或禁用 DampNull 造石機輸出。 |
| `enableObsidianGenerator` | 啟用或禁用 DampNull 黑曜石生成機輸出。 |
| `enableSpongeUpgrade` | 啟用或禁用 DampNull 海綿升級。 |
| `voidFullItemsOnPickup` | 如果啟用，當匹配的儲存槽容量已滿時，DeepNull 自動拾取仍將吸收並清空匹配的物品。 |
| `voidFullFluidsOnSponge` | 如果啟用，當匹配的儲罐已滿時，海綿升級仍將吸收並清空匹配的流體。 |
| `enableChemicalStorage` | 啟用或禁用通用機械化學儲存和傳輸支援。 |
| `dockGeneratorBufferSize` | 設定造石機 DampNull 使用的隱藏停靠輸出緩衝區大小。 |

## 稱號數值陣列

這些伺服器設定按階層順序讀取：

`Redstone, Lapis, Iron, Gold, Diamond, Emerald, Creative`

| 設定 | 它控制的內容 |
| --- | --- |
| `itemCapacityByTier` | DeepNull 每個欄位的物品容量。 |
| `fluidCapacityByTier` | DampNull 每個蓄水槽的流體容量。 |
| `energyCapacityByTier` | 能量升級的 FE 容量。 |
| `deepEnergyCapacityByTier` | 深層能量升級的 FE 容量。 |
| `energyTransferByTier` | 能量升級的 FE 傳輸速率。 |
| `deepEnergyTransferByTier` | 深層能量升級的 FE 傳輸速率。 |
| `dampNullTankCountByTier` | DampNull 每階蓄水槽數量。 |
| `stoneGenerationRateByTier` | 造石機每階輸出速率。 |
| `spongeAbsorbLimitByTier` | 為保持相容性而保留的舊版設定。 海綿現在吸收範圍內所有可見的源方塊。 |
| `spongeRangeWidthByTier` | 海綿升級每階水平範圍大小。 |
| `spongeRangeHeightByTier` | 海綿升級每階垂直範圍大小。 |

## 相關頁面

- [控制、JEI 和自動化](controls-jei-and-automation.md)
- [DeepNulls](deepnulls.md)
- [DampNulls](dampnulls.md)
