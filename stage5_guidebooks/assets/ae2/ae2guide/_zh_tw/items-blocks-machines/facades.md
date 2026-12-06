---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "偽裝塊"
  icon: facade
  icon_components:
    "ae2:facade_item": "minecraft:stone"
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:facade
---

# 偽裝塊

偽裝板可用於讓你的據點看起來更整潔。
它們可以覆蓋兩種尺寸的線纜，並且可以由多種方塊製成。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/facades_1.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

雖然偽裝板可以覆蓋線纜的各個側面， [子元件](../ae2-mechanics/cable-subparts.md) 和線纜連線
是允許凸出的。

<GameScene zoom="6"  interactive={true}>
  <ImportStructure src="../assets/assemblies/facades_2.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

巧妙地使用它們可以提升你基地的美觀度，或者製作出每一面都有不同材質的方塊。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/facades_3.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 隱藏偽裝方塊

手持 <ItemLink id="network_tool" /> 在任一手手持

你可以與隱藏偽裝塊後的方塊互動，而無需先移除偽裝塊。

## 配方

要製作一個帶有某方塊紋理的偽裝板，將該方塊放置在4個 <ItemLink id="cable_anchor" />.

![偽裝板配方](../assets/diagrams/facade_recipe.png)
