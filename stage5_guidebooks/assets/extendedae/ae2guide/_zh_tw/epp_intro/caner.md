---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "ME裝罐器"
    icon: extendedae:caner
categories:
- extended devices
item_ids:
- extendedae:caner
---

# ME裝罐器

<BlockImage id="extendedae:caner" scale="8"></BlockImage>

ME裝罐器是一種可以裝罐各種資源的機器，包括流體、通用機械氣體、植物魔法魔力，甚至能量！

第一個欄位放置填充資源，第二個欄位放置待填充的容器。

它執行需要能量，每次操作消耗 80 AE。

![GUI](../pic/caner_gui.png)

預設情況下，它只填充流體。 你需要安裝相應的附屬才能使其填充其他資源。

## 支援的附屬

- 應用通量
- 應用能源：通用機械附屬
- 應用能源：植物魔法附屬

## 使用ME裝罐器自動合成

只有頂部和底部可以接收能量並連線至網路。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../structure/caner_example.snbt"></ImportStructure>
</GameScene>

ME裝罐器的簡單搭建。 當ME裝罐器從……接收原料時，會自動彈出已填充的物品 <ItemLink id="ae2:pattern_provider" />.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../structure/caner_auto.snbt"></ImportStructure>
</GameScene>

樣板必須只包含用於填充的資源和待填充的容器。 以下是一些示例：

裝滿水桶：

![P1](../pic/fill_water.png)

為能量板充能（需要應用通量）：

![P1](../pic/fill_energy.png)


## 拆罐

ME裝罐器也可以在排空模式下從容器中抽取資源。 你需要交換樣板中的輸入和輸出。
