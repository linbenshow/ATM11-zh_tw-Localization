---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "升級卡"
  icon: speed_card
  position: 410
categories:
- tools
item_ids:
- ae2:basic_card
- ae2:advanced_card
- ae2:redstone_card
- ae2:capacity_card
- ae2:void_card
- ae2:fuzzy_card
- ae2:speed_card
- ae2:inverter_card
- ae2:crafting_card
- ae2:equal_distribution_card
- ae2:energy_card
---

# 升級卡

<Row>
  <ItemImage id="redstone_card" scale="2" />

  <ItemImage id="capacity_card" scale="2" />

  <ItemImage id="void_card" scale="2" />

  <ItemImage id="fuzzy_card" scale="2" />

  <ItemImage id="speed_card" scale="2" />

  <ItemImage id="inverter_card" scale="2" />

  <ItemImage id="crafting_card" scale="2" />

  <ItemImage id="equal_distribution_card" scale="2" />

  <ItemImage id="energy_card" scale="2" />
</Row>

升級卡會改變AE2的行為 [裝置](../ae2-mechanics/devices.md) 和機器，提高它們的速度，改善它們的
過濾容量，啟用紅石控制等。

## 卡元件

<Row>
  <ItemImage id="basic_card" scale="2" />

  <ItemImage id="advanced_card" scale="2" />
</Row>

卡片可以使用基礎或高階基板合成

<Row>
  <RecipeFor id="basic_card" />

  <RecipeFor id="advanced_card" />
</Row>

## 紅石卡

<ItemImage id="redstone_card" scale="2" />

紅石卡增加了紅石控制功能，在裝置的GUI中新增一個開關按鈕，用於在各種紅石條件之間切換。

<RecipeFor id="redstone_card" />

## 容量卡

<ItemImage id="capacity_card" scale="2" />

容量卡可以增加輸入匯流排、輸出匯流排、儲存匯流排以及成型面板的過濾欄位數。

<RecipeFor id="capacity_card" />

## 溢位銷燬卡

<ItemImage id="void_card" scale="2" />

溢位銷燬卡可用於 [儲存元件](storage_cells.md) 在 <ItemLink id="cell_workbench" />
如果儲存元件已滿，將會刪除進入的物品。 （請務必 [分割槽](cell_workbench.md) 你的儲存元！) 結合均分卡，
如果該儲存元件中特定物品的分割槽已滿，即使其他物品的分割槽是空的，這些物品也會被虛空銷燬。

<RecipeFor id="void_card" />

## 模糊卡

<ItemImage id="fuzzy_card" scale="2" />

模糊卡允許帶有過濾器的裝置和工具根據耐久度進行過濾和/或忽略物品NBT，允許你匯出
所有鐵斧，無論耐久度和魔咒如何，或者只匯出受損的鑽石劍，而不是完全修復的。

下面是模糊傷害比較模式的工作示例，左側是
匯流排配置中，上方為對比物品。

| 25%                    | 10% 受損的鎬 | 30% 受損的鎬 | 80% 受損的鎬 | 完全修復的鎬 |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 瀕臨損壞的鎬  | ✅                   | \*\*\*\*            | \*\*\*\*            | \*\*\*\*            |
| 完全修復的鎬 | \*\*\*\*            | ✅                   | ✅                   | ✅                   |

| 50%                    | 10% 受損的鎬 | 30% 受損的鎬 | 80% 受損的鎬 | 完全修復的鎬 |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 瀕臨損壞的鎬  | ✅                   | ✅                   | \*\*\*\*            | \*\*\*\*            |
| 完全修復的鎬 | \*\*\*\*            | \*\*\*\*            | ✅                   | ✅                   |

| 75%                    | 10% 受損的鎬 | 30% 受損的鎬 | 80% 受損的鎬 | 完全修復的鎬 |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 瀕臨損壞的鎬  | ✅                   | ✅                   | \*\*\*\*            | \*\*\*\*            |
| 完全修復的鎬 | \*\*\*\*            |                     | ✅                   | ✅                   |

| 99%                    | 10% 受損的鎬 | 30% 受損的鎬 | 80% 受損的鎬 | 完全修復的鎬 |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 瀕臨損壞的鎬  | ✅                   | ✅                   | ✅                   | \*\*\*\*            |
| 完全修復的鎬 | \*\*\*\*            | \*\*\*\*            | \*\*\*\*            | ✅                   |

| 忽略                 | 10% 受損的鎬 | 30% 受損的鎬 | 80% 受損的鎬 | 完全修復的鎬 |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 瀕臨損壞的鎬  | ✅                   | ✅                   | ✅                   | **✅**               |
| 完全修復的鎬 | **✅**               | **✅**               | **✅**               | ✅                   |

<RecipeFor id="fuzzy_card" />

## 加速卡

<ItemImage id="speed_card" scale="2" />

加速卡能讓一切執行得更快。 輸入匯流排和輸出匯流排每次操作可以移動更多物品，
壓印器和裝配機也能更快地完成操作。

<RecipeFor id="speed_card" />

## 反相卡

<ItemImage id="inverter_card" scale="2" />

反相卡會將裝置和工具中的過濾器從白名單切換為黑名單。

<RecipeFor id="inverter_card" />

## 合成卡

<ItemImage id="crafting_card" scale="2" />

合成卡允許該裝置向你的 [自動合成](../ae2-mechanics/autocrafting.md)
系統以獲取其所需的物品。

<RecipeFor id="crafting_card" />

## 均分卡

<ItemImage id="equal_distribution_card" scale="2" />

均分卡可用於 [儲存元件](storage_cells.md) 在 <ItemLink id="cell_workbench" />. 它們
根據卡片的情況將儲存元分割為等大的分割槽 [分割槽](cell_workbench.md) to.
這可以防止單一物品型別將元件完全填滿。

<RecipeFor id="equal_distribution_card" />

## 能量卡

<ItemImage id="energy_card" scale="2" />

能量卡為行動式終端等特定工具增加更多能量快取，並讓 <ItemLink id="vibration_chamber" />
更加高效。

<RecipeFor id="energy_card" />
