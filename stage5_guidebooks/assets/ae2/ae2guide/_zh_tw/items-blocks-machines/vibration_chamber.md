---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "諧振倉"
  icon: vibration_chamber
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:vibration_chamber
---

# 諧振倉

<BlockImage id="vibration_chamber" p:active="true" scale="8" />

雖然為你的網路提供 [能量](../ae2-mechanics/energy.md) 給你的網路的主要方式是
<ItemLink id="energy_acceptor" />，諧振倉可以直接產生少量到中等數量的 AE。

預設情況下（無 [升級卡](upgrade_cards.md) 以及預設配置），它的輸出為 40 AE/t。

當網路的 [能量](../ae2-mechanics/energy.md) 儲存已滿時，諧振倉會降速以節省
燃料，但它無法完全關閉。

## 設定

*   諧振倉提供全域性設定入口，用於選擇以 AE 還是 E/FE 顯示能量。

## 升級卡

諧振倉支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="energy_card" /> 將倉室的效率提高 +50%，最高可達 +150%，即基礎效率的 250%。
*   <ItemLink id="speed_card" /> 將倉室的燃燒速率提高 +50%，最高可達 +150%，即基礎功率輸出的 250%。

## 配置

諧振倉的屬性可以在你的遊戲配置資料夾中 AE2 資料夾內的 common.json 中編輯。 `.minecraft\`
directory.

*   `baseEnergyPerFuelTick` sets the base, un-upgraded efficiency of the vibration chamber.
*   `minEnergyPerGameTick` sets the lowest possible energy generation (the chamber will always slowly use some fuel, even if the network
    requires no energy).
*   `maxEnergyPerGameTick` 設定諧振倉未升級時的最大輸出（和速度）。

## 配方

<RecipeFor id="vibration_chamber" />
