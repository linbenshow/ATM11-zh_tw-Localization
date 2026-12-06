---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "充電器"
  icon: charger
  position: 310
categories:
- machines
item_ids:
- ae2:charger
---

# 充電器

<BlockImage id="charger" scale="8" />

充電器提供了一種充能方式
支援的工具，以及 <ItemLink id="certus_quartz_crystal" />.

能量可以透過頂部或底部提供，透過AE2的 [線纜](cables.md)，或其他模組的能量線纜。 它可以
接受應用能源2的電力 (AE) 或 Forge能量 (FE)。 物品可以從任意一側插入或取出。 只有產物可以
被取出，因此無需使用過濾器來防止誤取未充能的賽特斯石英水晶而非已充能的賽特斯石英。 可使用
<ItemLink id="certus_quartz_wrench" /> 以便於實現自動化。

可用於製作 <ItemLink id="charged_certus_quartz_crystal" />
來自 <ItemLink id="certus_quartz_crystal" />，以及 <ItemLink id="meteorite_compass" /> 來自 <ItemLink id="minecraft:compass" />.

要手動為其充能，放置一個 <ItemLink id="crank" /> 放在頂部或底部，然後右鍵點選直到物品充能完成。

它同時也作為 [福魯伊克斯研究員](fluix_researcher.md).

## 輕鬆自動化

例如，利用可旋轉性，你可以像這樣半自動化充電器：

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/charger_hopper.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配方

<RecipeFor id="charger" />
