---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "能源接收器"
  icon: energy_acceptor
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:energy_acceptor
---

# 能源接收器

<Row gap="20">
<BlockImage id="energy_acceptor" scale="8" /> 

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/cable_energy_acceptor.snbt" />
</GameScene>
</Row>

能源接收器將其他科技模組的常見能量形式轉換為AE2內部的 [能量](../ae2-mechanics/energy.md),
AE. 雖然 <ItemLink id="controller" /> 也可以執行此操作，但控制器的表面非常寶貴，因此通常最好使用一個能源
接收器來代替。

Forge能量和Techreborn能量的轉換比例為

*   2 FE = 1 AE (Forge)
*   1 E  = 2 AE (Fabric)

轉換速度完全取決於你的網路能儲存多少AE，其原因在
[本頁](../ae2-mechanics/energy.md).

## 變體

能源接收器有 2 種不同的變體：普通型和平面型/[子元件](../ae2-mechanics/cable-subparts.md). 這允許你將某些裝置搭建得更加緊湊。

能源接收器可以在合成終端中在普通和扁平形態之間互換。

## 配方

<RecipeFor id="energy_acceptor" />

<RecipeFor id="cable_energy_acceptor" />