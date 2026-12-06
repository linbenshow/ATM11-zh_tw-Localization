---
navigation:
  parent: example-setups/example-setups-index.md
  title: "流體卸料器或填充機"
  icon: io_port
---

# 流體卸料器或填充機

有人可能會問：“我如何將元件中的物品快速清空到箱子或抽屜陣列或揹包中，或者反過來，從同樣的地方填滿元件？”

答案是使用一個 <ItemLink id="io_port" /> 以及一些子網劃分來限制它可以將物品放入或從中拉取的位置。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/cell_dumper_filler.snbt" />

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 2 1">
        (1) IO埠：可以透過箭頭按鈕設定為“向網路傳輸資料”或“向儲存單元傳輸資料”
        在GUI中間。擁有3張加速卡。
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0.7 0" max="1 1 1">
        （2）儲存匯流排：在其預設配置介面中。
  </BoxAnnotation>

<BoxAnnotation color="#33dd33" min="0 1 0" max="1 2 1">
        將你想要填充或清空的任何物品放置在此處。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0.35 0.35" max="2.3 0.65 0.65">
        石英纖維：僅當能量源是另一個網路時才需要。
  </BoxAnnotation>

<DiamondAnnotation pos="3 0.5 0.5" color="#00ff00">
        連線到某個能源，例如另一個網路或能源接收器。
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="io_port" /> (1) 可以透過箭頭按鈕設定為“向網路傳輸資料”或“向儲存單元傳輸資料”
  在GUI中間。 它安裝了3張加速卡以達到最大速度。
* 該 <ItemLink id="storage_bus" /> （2）處於其預設配置介面中。

## 工作原理

### 在“傳輸至網路”模式下

1. 該 <ItemLink id="io_port" /> 嘗試傾倒放入的 [儲存單元](../items-blocks-machines/storage_cells.md).
    進入 [網路儲存](../ae2-mechanics/import-export-storage.md).
2. 該子網上唯一的儲存是 <ItemLink id="storage_bus" />，它儲存物品或流體等。 進入任意
    你放置在它前面的。
* 該 <ItemLink id="energy_cell" /> 提供足夠大的 [能量](../ae2-mechanics/energy.md) 使網路
    不會因每遊戲刻傳輸大量物品的能量消耗而耗盡。

### 在“傳輸至儲存元件”模式下

1. 該 <ItemLink id="io_port" /> 嘗試將 [網路儲存](../ae2-mechanics/import-export-storage.md)
   放入的 [儲存單元](../items-blocks-machines/storage_cells.md).
2. 該子網上唯一的儲存是 <ItemLink id="storage_bus" />，它抽取物品或流體等。 從任意
   你放置在它前面的。
* 該 <ItemLink id="energy_cell" /> 提供足夠大的 [能量](../ae2-mechanics/energy.md) 使網路
  不會因每遊戲刻傳輸大量物品的能量消耗而耗盡。