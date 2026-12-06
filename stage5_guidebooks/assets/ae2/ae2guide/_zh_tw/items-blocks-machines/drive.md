---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME驅動器"
  icon: drive
  position: 210
categories:
- devices
item_ids:
- ae2:drive
---

# ME 驅動器

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/drive.snbt" />
</GameScene>

驅動器是 [裝置](../ae2-mechanics/devices.md) 你將你的 [儲存元件](storage_cells.md) 接入以便將其用於
[網路儲存](../ae2-mechanics/import-export-storage.md). 它有10個插槽，每個插槽可以放入一個元件。

你可以使用漏斗或AE2匯流排等任何物品物流手段，從它的容器中推入或取出元件。

它可以用 <ItemLink id="certus_quartz_wrench" />.

## 元件狀態指示燈

驅動器中的元件上有一個指示燈，顯示其狀態：

| 顏色  | 狀態                                                                           |
| :----- | :------------------------------------------------------------------------------- |
| 綠色  | 空閒                                                                            |
| 藍色   | 含有部分內容                                                                |
| 橙色 | [型別](../ae2-mechanics/bytes-and-types.md) 已滿，無法新增新型別     |
| 紅色    | [位元組](../ae2-mechanics/bytes-and-types.md) 已滿，無法存入更多物品 |
| 黑色  | 無能量或驅動器沒有 [頻道](../ae2-mechanics/channels.md)                 |

## 優先順序

點選 GUI 右上角的扳手即可設定優先順序。
進入網路的物品將從最高優先順序的儲存開始，
它們的首個目的地。 當兩個儲存或元件的優先順序相同時，
如果某個儲存已包含該物品，它們將優先使用該儲存而非其他
other. 任意 [分割槽](cell_workbench.md) 元件將被視為已經含有該物品
當與其他儲存處於同一優先順序組時。 從儲存中移出的物品將
從優先順序最低的儲存中移除。 這種優先順序系統意味著當物品被存入和取出時
從網路儲存中取出物品時，高優先順序的儲存會被填滿，而低優先順序的儲存會被清空。

## 配方

<RecipeFor id="drive" />
