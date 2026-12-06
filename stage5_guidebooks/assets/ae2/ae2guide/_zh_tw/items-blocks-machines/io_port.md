---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME-IO埠"
  icon: io_port
  position: 210
categories:
- devices
item_ids:
- ae2:io_port
---

# ME-IO埠

<BlockImage id="io_port" p:powered="true" scale="8" />

IO 埠允許你快速填充或清空 [儲存元件](../items-blocks-machines/storage_cells.md) 到或從
[網路儲存](../ae2-mechanics/import-export-storage.md).

它可以用 <ItemLink id="certus_quartz_wrench" />.

## 設定

*   IO 埠可以被設定為在儲存單元為空、已滿或工作完成時，將儲存單元移動到輸出槽。
*   如果一個 <ItemLink id="redstone_card" /> 被插入時，將會有各種紅石條件的選項
*   在介面中心，有一個箭頭用於設定物品的傳輸方向，從儲存單元傳輸到 [網路儲存](../ae2-mechanics/import-export-storage.md),
    或從儲存傳輸到儲存單元。

## 升級卡

IO 埠支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="speed_card" /> 增加每次操作移動物品的數量
*   <ItemLink id="redstone_card" /> 新增紅石控制，允許在高訊號、低訊號時啟用，或每脈衝一次

## 配方

<RecipeFor id="io_port" />
