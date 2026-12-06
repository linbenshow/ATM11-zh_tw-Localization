---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "控制器"
  icon: controller
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:controller
---

# 控制器

<BlockImage id="controller" p:state="online" scale="8" />

一個 [ME網路](../ae2-mechanics/me-network-connections.md).
沒有它，網路將是“臨時”的，並且最多只能有 8 個使用頻道的 [裝置](../ae2-mechanics/devices.md) total.

一個區域內無法放置2個控制器 [ME網路](../ae2-mechanics/me-network-connections.md).

控制器提供 32 個 [頻道](../ae2-mechanics/channels.md) 每面。

每個控制器方塊需要消耗 6 AE/t 來
功能。 每個控制器方塊可以儲存 8000 AE，因此較大的網路可能需要額外的
能量儲存。 參見 [能量](../ae2-mechanics/energy.md) 以獲取詳細資訊。

多方塊結構控制器可以以相當自由的形式建造。

<GameScene zoom="2" background="transparent">
  <ImportStructure src="../assets/assemblies/controllers.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

然而，必須遵循幾條規則：

1.  一個 [ME網路](../ae2-mechanics/me-network-connections.md) 上的所有控制器方塊必須相連；否則方塊將會變紅。
2.  控制器的大小必須在 7x7x7 以內；否則它將變紅。
3.  一個控制器在最多 1 個軸向上可以有 2 個相鄰方塊；如果方塊違反此規則，它將被禁用並變紅。

<GameScene zoom="2" background="transparent">
  <ImportStructure src="../assets/assemblies/controller_rules.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

只要遵循所有規則並供電，控制器就應該會發光並
迴圈顏色。

你可以右鍵點選控制器來獲取與 <ItemLink id="network_tool" />

## 配方

<RecipeFor id="controller" />
