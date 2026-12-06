---
navigation:
  parent: example-setups/example-setups-index.md
  title: "自動充電"
  icon: charger
---

# 自動充電

請注意，由於此裝置使用了 <ItemLink id="pattern_provider" />，它旨在整合到你的 [自動合成](../ae2-mechanics/autocrafting.md)
setup. 如果你只想自動化一個 <ItemLink id="charger" /> 獨立版，請使用漏斗、箱子之類的東西。

一臺 <ItemLink id="charger" /> 相當簡單。 一個 <ItemLink id="pattern_provider" /> 將原料推入充電器，然後一個 [管道子網](pipe-subnet.md)
或其他物品管道將結果推回供應器。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/charger_automation.snbt" />

<BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        （1）樣板供應器：處於其預設配置，帶有相關的處理樣板。同時也為充電器提供電力。

        ![充電器樣板](../assets/diagrams/charger_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 0" max="1 1.3 1">
        （2）匯入匯流排：處於其預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        （3）儲存匯流排：處於其預設配置。
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="pattern_provider" /> (1) 使用預設配置，並配有相關 <ItemLink id="processing_pattern" />.
  它也為 <ItemLink id="charger" /> 用 [能量](../ae2-mechanics/energy.md) 因為它就像一個 [管道](../items-blocks-machines/cables.md).
  
    ![Charger Pattern](../assets/diagrams/charger_pattern.png)

* 該 <ItemLink id="import_bus" /> （2）處於其預設配置介面中。
* 該 <ItemLink id="storage_bus" /> (3) 處於其預設配置。

## 工作原理

1. 該 <ItemLink id="pattern_provider" /> 將原料推入 <ItemLink id="charger" />.
2. 充電器執行其充電工作。
3. 該 <ItemLink id="import_bus" /> 在綠色子網上從充電器中取出結果，並嘗試將其存入
   [網路儲存](../ae2-mechanics/import-export-storage.md).
4. 綠色子網上唯一的儲存裝置是 <ItemLink id="storage_bus" />，它將合成的物品儲存在樣板供應器中，使其返回主網路。
