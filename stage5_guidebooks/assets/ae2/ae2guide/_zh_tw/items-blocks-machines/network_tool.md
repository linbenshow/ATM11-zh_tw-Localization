---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "網路工具"
  icon: network_tool
  position: 410
categories:
- tools
item_ids:
- ae2:network_tool
---

# 網路工具

<ItemImage id="network_tool" scale="4" />

網路工具是一把經過改裝的 [扳手](wrench.md) 並顯示網路診斷資訊且可以儲存 [升級卡](upgrade_cards.md).
配方 [子元件](../ae2-mechanics/cable-subparts.md)
從線纜上拆卸，但它無法旋轉物品。

它有9個欄位用於儲存 [升級卡](upgrade_cards.md)，並且如果該工具位於你的物品欄中，它們將在任何 AE2 裝置的介面內可用
位於你物品欄的任何位置時。

右鍵點選網路的任意部分將顯示一個診斷資訊視窗，類似於右鍵點選一個 <ItemLink id="controller" />.
此視窗顯示：

*   網路上正在使用的頻道數量
*   全域性設定開關，用於在 AE 或 FE 之間切換顯示的能量單位
*   的量 [能量](../ae2-mechanics/energy.md) 儲存在網路中的能量，以及網路的最大能量容量
*   網路正在接收和使用的能量量
*   所有 [裝置](../ae2-mechanics/devices.md) 和網路上的元件

在擺弄網路時，這個視窗也有助於判斷兩個不同的線纜或裝置是否屬於同一網路
[子網路](../ae2-mechanics/subnetworks.md).

## 隱藏偽裝方塊

<ItemLink id="facade" /> 會在你手中持有網路工具時隱藏。

你可以與隱藏偽裝塊後的方塊互動，而無需先移除偽裝塊。

## 配方

<RecipeFor id="network_tool" />
