---
navigation:
  parent: example-setups/example-setups-index.md
  title: "儲存狀態發信器自動補給"
  icon: level_emitter
---

# 儲存狀態發信器自動補給

有人可能會問：“我該如何保持一定數量的物品庫存，並在需要時合成更多？”

一種解決方案是使用 <ItemLink id="export_bus" />, <ItemLink id="level_emitter" />，以及 <ItemLink id="crafting_card" /> 以自動請求新物品
從你的網路 [自動合成](../ae2-mechanics/autocrafting.md). 此設定用於維持大量單一物品。

你當然可以透過省略等級發射器和紅石卡，讓你的網路持續進行合成。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/level_emitter_autostocking.snbt" />

  <BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (1) 輸出匯流排：已過濾為所需物品。裝有紅石卡和合成卡。紅石模式設定為
        “收到訊號工作”，合成行為設定為“不使用已儲存物品”。
        <Row><ItemImage id="redstone_card" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0.7 1 0" max="1 2 1">
        (2) 儲存狀態發信器：已配置所需物品和數量，設定為“當數量低於限制時發信”。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (3) 介面：處於其預設配置。
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="export_bus" /> (1) 已過濾為所需物品。 它有一個 <ItemLink id="redstone_card" /> 和 <ItemLink id="crafting_card" />.
  “紅石模式”設定為“收到訊號工作”，“合成行為”設定為“不使用已儲存物品”。
* 該 <ItemLink id="level_emitter" /> (2) 已配置所需物品和數量，並設定為“當數量低於限制時發信”。
* 該 <ItemLink id="interface" /> (3) 處於其預設配置。

## 工作原理

1. 如果 [網路儲存](../ae2-mechanics/import-export-storage.md) 低於
   <ItemLink id="level_emitter" />，它將發出紅石訊號。
2. 當接收到紅石訊號時（並且由於 <ItemLink id="crafting_card" /> 並且被設定為不使用已儲存物品），
   該 <ItemLink id="export_bus" /> 將請求網路的 [自動合成](../ae2-mechanics/autocrafting.md) 合成
   更多的所需物品，然後將其匯出。
3. 在將物品推入其中後（且未配置在其內部容器中放置任何物品），該 <ItemLink id="interface" /> 會將該物品推入網路儲存。