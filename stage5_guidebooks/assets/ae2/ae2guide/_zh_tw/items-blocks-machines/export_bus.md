---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME輸出匯流排"
  icon: export_bus
  position: 220
categories:
- devices
item_ids:
- ae2:export_bus
---

# 輸出匯流排

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/export_bus.snbt" />
</GameScene>

輸出匯流排從其中抽取物品和流體（以及附屬可能提供的其它任何東西） [網路儲存](../ae2-mechanics/import-export-storage.md)
並將其推入所接觸的容器中。

為了減少卡頓，如果輸出匯流排近期未匯出任何物品，它會進入一種
“睡眠模式”，在此模式下它執行緩慢，並在成功匯出物品時喚醒並加速至全速（每秒 4 次操作）。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

## 過濾

預設情況下，匯流排不會匯出任何物品。 放入其過濾欄位的物品將作為白名單，
從而允許匯出這些特定的物品。

即使你實際上並沒有該物品，也可以將物品和流體從 JEI/REI 拖入欄位。

手持流體容器（如桶或儲罐）右鍵，可將該流體設定為過濾器，而不是桶或儲罐物品。

## 升級卡

輸出匯流排支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="capacity_card" /> 增加過濾欄位數。
*   <ItemLink id="speed_card" /> 增加每次操作移動的物品數量。
*   <ItemLink id="fuzzy_card" /> 讓匯流排根據耐久度進行過濾，和/或忽略物品NBT。
*   <ItemLink id="crafting_card" /> 允許匯流排向你的 [自動合成](../ae2-mechanics/autocrafting.md)
    系統以獲取其所需的物品。 可以設定為如果可能則從儲存中取出物品，或者始終發起請求
    以便合成新物品。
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
