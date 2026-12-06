---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "量子橋"
  icon: quantum_ring
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:quantum_link
- ae2:quantum_ring
---

# 量子環

![一個已形成的量子環](../assets/diagrams/quantum_bridge_demonstration.png)

量子環可以延伸 [網路](../ae2-mechanics/me-network-connections.md) 跨越無限距離，甚至跨越維度。
它們總共可承載32個頻道（無論線纜如何連線到各個面），本質上
表現得像一個無線 [緻密線纜](cables.md#dense-cable).

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/quantum_bridge_internal_structure_1.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/quantum_bridge_internal_structure_2.snbt" />

  <BoxAnnotation color="#33dd33" min="1 1 1" max="6 2 3">
        兩個端點之間的一條虛擬線纜
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

值得注意的是， **遊戲必須載入兩側** 因此一個 <ItemLink id="spatial_anchor" /> 或者必須使用其他區塊載入器
如果兩側相距很遠。

# 量子之環

<BlockImage id="quantum_ring" scale="8" />

將8個此類方塊放置在 <ItemLink id="quantum_link" /> 將建立一個
量子環。 僅4個 <ItemLink id="quantum_ring" /> 相鄰的方塊
該 <ItemLink id="quantum_link" /> 將接受網路連線，
4個角落方塊無法連線到線纜。

## 配方

<RecipeFor id="quantum_ring" />

# 量子連結室

<BlockImage id="quantum_link" scale="8" />

被一個 <ItemLink id="quantum_ring" />
將形成一個量子環。 此方塊不連線任何線纜，僅註冊
作為完整橋樑所構成網路的一部分。

此方塊的容器只能容納一個 <ItemLink id="quantum_entangled_singularity" /> 並且
自動化可訪問。

## 配方

<RecipeFor id="quantum_link" />
