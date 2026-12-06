---
navigation:
  parent: example-setups/example-setups-index.md
  title: "介面自動補貨"
  icon: interface
---

# 介面自動補貨

有人可能會問：“我該如何保持一定數量的各種物品庫存，並在需要時自動合成更多？”

一種解決方案是使用 <ItemLink id="interface" /> 和 <ItemLink id="crafting_card" /> 以自動請求新物品
從你的網路 [自動合成](../ae2-mechanics/autocrafting.md). 這種搭建更適合於維護少量種類繁多
各種物品。

這個演示搭建被截斷了，以免它太寬，使用4個可能是最優的 <ItemLink id="interface" /> 和 4 <ItemLink id="storage_bus" />,
以使用全部8個 [通道](../ae2-mechanics/channels.md) 在普通 [管道](../items-blocks-machines/cables.md).

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_autostocking.snbt" />

<BoxAnnotation color="#dddddd" min="0 0 0" max="2 1 1">
        (1) 介面：設定為將所需物品保留在自身內。它們裝有合成卡。
        <ItemImage id="crafting_card" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 0" max="2 1.3 1">
        (2) 儲存匯流排：“輸入/輸出模式”設定為“僅取出”。
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="interface" /> (1) 被設定為將所需物品保留在自身內部，透過將所需物品點選放入它們的
   上方欄位或從 JEI 拖入上方欄位，然後點選欄位上方的扳手圖示來設定數量。 它們擁有 <ItemLink id="crafting_card" />.
* 該 <ItemLink id="storage_bus" /> (2) 被設定為將“輸入/輸出模式”設為“僅取出”。

## 工作原理

1. 如果安裝了 <ItemLink id="interface" /> 無法從 [網路儲存](../ae2-mechanics/import-export-storage.md),
   （並且它有一個 <ItemLink id="crafting_card" />），它將請求網路的 [自動合成](../ae2-mechanics/autocrafting.md) 合成更多該物品。
2. 該 <ItemLink id="storage_bus" /> 允許網路訪問介面的內容。