---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "紅石中繼匯流排"
  icon: toggle_bus
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:toggle_bus
- ae2:inverted_toggle_bus
---

# 切換匯流排

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/assemblies/toggle_bus.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

一種功能類似於 <ItemLink id="fluix_glass_cable" /> 或其他線纜，但它
允許透過紅石切換其連線狀態。 這允許你切斷
ME網路的一部分。 [ME網路](../ae2-mechanics/me-network-connections.md).

當提供紅石訊號時，該部件會啟用連線， <ItemLink id="inverted_toggle_bus" /> 提供相反的
行為，方式是改為禁用連線。

值得注意的是，切換這些可能會導致網路重啟並重新計算已連線的裝置。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

## 配方

<RecipeFor id="toggle_bus" />

<RecipeFor id="inverted_toggle_bus" />
