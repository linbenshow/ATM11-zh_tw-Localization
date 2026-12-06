---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "監控器"
  icon: storage_monitor
  position: 210
categories:
- devices
item_ids:
- ae2:storage_monitor
- ae2:conversion_monitor
---

# 監控器

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/assemblies/monitors.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

監控器允許在不開啟介面的情況下，視覺化並與單一物品或流體型別進行互動。

監控器將繼承 [管道](cables.md) 它們所安裝的。

如果監視器位於地板或天花板上，你可以用 <ItemLink id="certus_quartz_wrench" />.

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

# 儲存監控器

將顯示物品或流體及其數量。 把它們放在你的農場或其他東西旁邊……

需要 *不* 需要 [頻道](../ae2-mechanics/channels.md).

Keybinds:

*   手持物品右鍵點選或手持流體容器雙擊右鍵點選，將監控器設定為該物品/流體。
*   空手右鍵點選以清除監控器。
*   空手潛行右鍵點選以鎖定監控器。

## 配方

<RecipeFor id="storage_monitor" />

# 轉換監控器

轉換監控器與儲存監控器類似，但允許你存入或取出其配置的物品。

如果配置的物品是 [可自動合成](../ae2-mechanics/autocrafting.md) 但儲存中沒有，嘗試提取一個
物品將改為開啟一個介面以指定合成數量。

*需要* 需要 [頻道](../ae2-mechanics/channels.md).

附加按鍵繫結：

*   左鍵點選以提取一組所配置的物品（若儲存中沒有，則請求合成該物品）。
*   手持任意物品右鍵點選以存入該物品。
*   空手右鍵點選以將你物品欄中所有配置的物品存入。

## 配方

<RecipeFor id="conversion_monitor" />
