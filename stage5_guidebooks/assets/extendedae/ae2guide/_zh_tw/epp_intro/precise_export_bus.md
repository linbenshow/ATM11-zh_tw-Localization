---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "ME精確輸出匯流排"
    icon: extendedae:precise_export_bus
categories:
- extended devices
item_ids:
- extendedae:precise_export_bus
---

# ME精確輸出匯流排

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../structure/cable_precise_export_bus.snbt"></ImportStructure>
</GameScene>

ME精確輸出匯流排按指定數量匯出物品或流體。 僅當容器能接收全部輸出時才匯出。

## 示例

![GUI](../pic/pre_bus_gui1.png)

此設定每次操作匯出 3 個鵝卵石。 當網路內少於 3 個單位時，它將停止匯出。

![GUI](../pic/pre_bus_gui2.png)

當目標容器無法容納整個輸出時，它也會停止匯出。 該箱子只能再容納 2 個鵝卵石，因此輸出匯流排停止。
