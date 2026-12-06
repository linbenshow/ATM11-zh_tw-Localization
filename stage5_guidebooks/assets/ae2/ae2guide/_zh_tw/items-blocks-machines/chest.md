---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME箱子"
  icon: me_chest
  position: 210
categories:
- devices
item_ids:
- ae2:me_chest
---

# ME箱子

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/chest.snbt" />
</GameScene>

ME箱子就像一個帶有 <ItemLink id="terminal" />, <ItemLink id="drive" />，以及 <ItemLink id="energy_acceptor" />.
雖然它可以用作一個小型儲存網路，但它僅能容納一個 [儲存單元](../items-blocks-machines/storage_cells.md)
意味著它作為此用途的實用性有限

相反，它非常適合與安裝在內部的特定儲存元件進行互動。 其整合終端只能檢視和訪問
機架式軟碟機中的物品，而 [裝置](../ae2-mechanics/devices.md) 在主網路上的可以訪問任何 [網路儲存](../ae2-mechanics/import-export-storage.md),
包括ME箱子。

它有 2 種不同的 GUI，並且在物品傳輸方面具有方向性 與頂部終端互動會開啟整合終端 物品可以存入
透過此面存入已安裝的儲存單元，但不能提取。 與其它任何面互動會開啟帶有儲存單元欄位的GUI
相同的所有設定以及優先順序設定。 物品物流只能透過帶有元件插槽的那一面來存取箱子內的元件。

它可以用 <ItemLink id="certus_quartz_wrench" />.

它擁有一個微小的AE能量快取，因此如果未連線帶有 [能量單元](../items-blocks-machines/energy_cells.md),
一次性存入或取出過多物品可能會導致它電量不足。

終端可以用 <ItemLink id="color_applicator" />.

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/chest_color.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 設定

ME箱子擁有與 <ItemLink id="terminal" /> 或 <ItemLink id="crafting_terminal" />.
然而，它不支援 <ItemLink id="view_cell" />.

## 元件狀態指示燈

箱子內的元件上有一個指示燈，用於顯示其狀態：

| 顏色  | 狀態                                                                           |
| :----- | :------------------------------------------------------------------------------- |
| 綠色  | 空閒                                                                            |
| 藍色   | 含有部分內容                                                                |
| 橙色 | [型別](../ae2-mechanics/bytes-and-types.md) 已滿，無法新增新型別     |
| 紅色    | [位元組](../ae2-mechanics/bytes-and-types.md) 已滿，無法存入更多物品 |
| 黑色  | 無能量或驅動器沒有 [頻道](../ae2-mechanics/channels.md)                 |

## 優先順序

優先順序可以透過點選單元槽GUI右上角的扳手來設定。
進入網路的物品將從最高優先順序的儲存開始，
它們的首個目的地。 當兩個儲存或元件的優先順序相同時，
如果某個儲存已包含該物品，它們將優先使用該儲存而非其他
other. 任意 [分割槽](cell_workbench.md) 元件將被視為已經含有該物品
當與其他儲存處於同一優先順序組時。 從儲存中移出的物品將
從優先順序最低的儲存中移除。 這種優先順序系統意味著當物品被存入和取出時
從網路儲存中取出物品時，高優先順序的儲存會被填滿，而低優先順序的儲存會被清空。

## 配方

<RecipeFor id="me_chest" />
