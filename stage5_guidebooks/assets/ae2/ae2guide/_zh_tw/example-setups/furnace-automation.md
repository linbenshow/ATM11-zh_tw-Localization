---
navigation:
  parent: example-setups/example-setups-index.md
  title: "熔爐自動化"
  icon: minecraft:furnace
---

# 熔爐自動化

請注意，由於此裝置使用了 <ItemLink id="pattern_provider" />，它旨在整合到你的 [自動合成](../ae2-mechanics/autocrafting.md)
setup. 如果你只是想獨立自動化一個熔爐，使用漏斗、箱子之類的就行。

一臺 <ItemLink id="minecraft:furnace" /> 的自動化比像 [充電器](../example-setups/charger-automation.md).
熔爐需要從兩個不同的側面輸入，並從第三個側面提取。 待冶煉物品必須從頂面推入，
燃料必須從側面推入，產物必須從底部拉出。 

這可以透過一個 <ItemLink id="pattern_provider" />
在頂部，一個 <ItemLink id="export_bus" /> 在側面以持續推入燃料，以及一個 <ItemLink id="import_bus" /> 在
底部，將產物匯入網路。 然而，這使用了 3 [通道](../ae2-mechanics/channels.md).

以下是你僅用 1 個頻道就能做到的方法：

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/furnace_automation.snbt" />

<BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (1) 樣板供應器：使用賽特斯石英扳手設定的方向變體，配備相關的處理樣板。

        ![鐵樣板](../assets/diagrams/furnace_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (2) 介面：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="1.3 2 1">
        (3) 儲存匯流排 #1：已過濾為僅限煤。
        <ItemImage id="minecraft:coal" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 2 0" max="1 2.3 1">
        (4) 儲存匯流排 #2：設定為過濾黑名單煤炭，使用了一張反相卡。
        <Row><ItemImage id="minecraft:coal" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="pattern_provider" /> (1) 使用預設配置，並配有相關 <ItemLink id="processing_pattern" />.
    透過使用一個 <ItemLink id="certus_quartz_wrench" /> 在上面

  ![鐵樣板](../assets/diagrams/furnace_pattern.png)

* 該 <ItemLink id="interface" /> （2）處於其預設配置介面中。
* 第一個 <ItemLink id="storage_bus" /> (3) 被過濾為煤炭，或者任何你想使用的燃料。
* 第二個 <ItemLink id="storage_bus" /> (4) 被過濾為黑名單，以排除你正在使用的燃料，使用一個 <ItemLink id="inverter_card" />.

## 工作原理

1. 該 <ItemLink id="pattern_provider" /> 將原料推入 <ItemLink id="interface" />.
   （實際上，作為一種最佳化，它直接透過儲存匯流排推入，就像它們是供應器表面的延伸一樣。 物品實際上從未進入介面。）
2. 介面被設定為不儲存任何物品，因此它嘗試將原料推入 [網路儲存](../ae2-mechanics/import-export-storage.md).
3. 綠色子網上唯一的儲存裝置是 <ItemLink id="storage_bus" />. 過濾為煤炭的匯流排透過側面將煤炭放入熔爐的燃料槽。
    過濾為非煤炭的匯流排透過頂面將待冶煉物品放入上方欄位。
4. 熔爐執行其熔鍊工作。
5. 漏斗從熔爐的底面拉取產物，並將其放入供應器的回收槽中，返回到主網路。
