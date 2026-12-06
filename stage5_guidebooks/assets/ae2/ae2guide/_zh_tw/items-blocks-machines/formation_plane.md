---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "成型面板"
  icon: formation_plane
  position: 210
categories:
- devices
item_ids:
- ae2:formation_plane
---

# 成型面板

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/formation_plane.snbt" />
</GameScene>

成型面板放置方塊並丟棄物品。 它的工作方式類似於一個僅存入 <ItemLink id="storage_bus" />,
當物品被“存”入時進行放置/丟棄 [裝置](../ae2-mechanics/devices.md) 存入 [網路儲存](../ae2-mechanics/import-export-storage.md),
像 <ItemLink id="import_bus" /> 和 <ItemLink id="interface" />.

<GameScene zoom="8" interactive={true}>
  <ImportStructure src="../assets/assemblies/formation_plane_demonstration.snbt" />
  <IsometricCamera yaw="255" pitch="30" />
</GameScene>

請注意，這些類似於匯入匯流排 -> 儲存匯流排和介面 -> 儲存匯流排的管道 [管道子網](../example-setups/pipe-subnet.md).

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/import_storage_pipe.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_storage_pipe.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

這 [裝置](../ae2-mechanics/devices.md) 利用了儲存匯流排在諸如 [管道子網](../example-setups/pipe-subnet.md),
而且在這些裝置中，如果你想掉落物品/放置方塊而不是運輸物品，它可以替代儲存匯流排。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

**記得在你的區塊認領中啟用假玩家**

## 過濾

預設情況下，該平面會放置/掉落任何東西。 放入其過濾槽的物品將作為白名單，僅
允許放置那些特定的物品。

即使你實際上並沒有該物品，也可以將物品和流體從 JEI/REI 拖入欄位。

手持流體容器（如桶或儲罐）右鍵，可將該流體設定為過濾器，而不是桶或儲罐物品。

## 優先順序

點選 GUI 右上角的扳手即可設定優先順序。
進入網路的物品將優先存入最高優先順序的儲存。

## 設定

*   該面板可以設定為在世界中放置方塊或丟棄物品

## 升級卡

成型面板支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="capacity_card" /> 增加過濾槽的數量
*   <ItemLink id="fuzzy_card" /> 允許面板根據耐久度進行過濾和/或忽略物品 NBT
*   <ItemLink id="inverter_card" /> 將過濾器從白名單切換到黑名單

## 配方

<RecipeFor id="formation_plane" />
