---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME輸入匯流排"
  icon: import_bus
  position: 220
categories:
- devices
item_ids:
- ae2:import_bus
---

# 輸入匯流排

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/import_bus.snbt" />
</GameScene>

輸入匯流排從其連線的容器中抽取物品和流體（以及附屬模組支援的其他內容），並將其推入
[網路儲存](../ae2-mechanics/import-export-storage.md).

為了減少延遲，如果輸入匯流排最近沒有匯入物品，它會進入一種
“睡眠模式”，此時執行緩慢，並在成功匯入物品時喚醒並加速至全速（每秒 4 次操作）。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

## 過濾

預設情況下，匯流排會匯入它可以訪問的所有內容。 放入其過濾槽的物品將作為白名單，僅
允許匯入那些特定的物品。

即使你實際上並沒有該物品，也可以將物品和流體從 JEI/REI 拖入欄位。

手持流體容器（如桶或儲罐）右鍵，可將該流體設定為過濾器，而不是桶或儲罐物品。

## 升級卡

匯入匯流排支援以下內容 [升級卡](upgrade_cards.md):

*   <ItemLink id="capacity_card" /> 增加過濾欄位數。
*   <ItemLink id="speed_card" /> 增加每次操作移動的物品數量。
*   <ItemLink id="fuzzy_card" /> 讓匯流排根據耐久度進行過濾，和/或忽略物品NBT。
*   <ItemLink id="inverter_card" /> 將過濾器從白名單切換為黑名單。
*   <ItemLink id="redstone_card" /> 新增紅石控制，使匯流排在高訊號、低訊號或每次脈衝時執行。

## 速度

| 加速卡 | 每次操作移動物品數 |
|:-------------------|:--------------------------|
| 0                  | 1                         |
| 1                  | 8                         |
| 2                  | 32                        |
| 3                  | 64                        |
| 4                  | 96                        |

## 配方

<RecipeFor id="import_bus" />
