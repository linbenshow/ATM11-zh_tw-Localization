---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "ME標籤儲存匯流排"
    icon: extendedae:tag_storage_bus
categories:
- extended devices
item_ids:
- extendedae:tag_storage_bus
---

# ME標籤儲存匯流排

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../structure/cable_tag_storage_bus.snbt"></ImportStructure>
</GameScene>

ME 標籤儲存匯流排是一個 <ItemLink id="ae2:storage_bus" /> 可以透過物品或流體標籤進行過濾，並支援基本邏輯運算子的裝置。

以下是一些示例：

- 僅接受原礦

`c:raw_materials/*`

- 接受所有錠和晶石

`c:ingots/* | c:gems/*`

