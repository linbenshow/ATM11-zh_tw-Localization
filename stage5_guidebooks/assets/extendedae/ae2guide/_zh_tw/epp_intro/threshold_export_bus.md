---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "ME閾值輸出匯流排"
    icon: extendedae:threshold_export_bus
categories:
- extended devices
item_ids:
- extendedae:threshold_export_bus
---

# ME閾值輸出匯流排

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../structure/cable_threshold_export_bus.snbt"></ImportStructure>
</GameScene>

當 ME 網路中儲存的物品數量高於或低於閾值時，ME 閾值輸出匯流排會進行工作。

## 示例

![GUI](../pic/thr_bus_gui1.png)

銅閾值設定為 128，因此當 ME 網路儲存的銅超過 128 時，該匯流排會匯出銅。

![GUI](../pic/thr_bus_gui2.png)

閾值與上方相同，但模式設為低於。 當 ME 網路儲存的銅少於 128 時，該匯流排會匯出銅。
