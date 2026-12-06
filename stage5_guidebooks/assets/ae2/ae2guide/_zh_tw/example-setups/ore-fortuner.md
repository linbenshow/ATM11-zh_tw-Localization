---
navigation:
  parent: example-setups/example-setups-index.md
  title: "自動礦石預測機"
  icon: minecraft:raw_iron
---

# 礦石時運自動化

該 <ItemLink id="annihilation_plane" /> 可以附魔任何鎬的附魔，包括時運，因此一個顯而易見的用途是
給幾個附魔時運，並讓 <ItemLink id="formation_plane" /> 和 <ItemLink id="annihilation_plane" /> 快速放置並
破壞礦石。

請注意，由於 <ItemLink id="import_bus" /> “加速至全速”，該裝置啟動時會較慢，然後在幾秒內達到全速。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/ore_fortuner.snbt" />

  <BoxAnnotation color="#dddddd" min="2.7 0 2" max="3 1 3">
        (1) 輸入匯流排：裡面有幾張加速卡。
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 2" max="2 1 2.3">
        (2) 成型面板：處於其預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 0.7" max="2 1 1">
        (3) 破壞面板：沒有GUI可配置，但附魔了時運。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 0 0" max="3 1 1">
        (4) 儲存匯流排：處於其預設配置。
  </BoxAnnotation>

<DiamondAnnotation pos="3.5 0.5 2.5" color="#00ff00">
        輸入
    </DiamondAnnotation>

<DiamondAnnotation pos="3.5 0.5 0.5" color="#00ff00">
        輸出
    </DiamondAnnotation>

<DiamondAnnotation pos="4 0.5 1.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

*   該 <ItemLink id="import_bus" /> (1) 裡面有幾張 <ItemLink id="speed_card" /> 裡面有 成型面板越多，需要的
    位於陣列中，因為它們能讓輸入匯流排一次提取更多物品。
*   該 <ItemLink id="formation_plane" /> (2) 處於其預設配置。
*   該 <ItemLink id="annihilation_plane" /> (3) 沒有GUI且無法配置，但附魔了時運。
*   該 <ItemLink id="storage_bus" /> （4）處於其預設配置介面中。

## 工作原理

1.  該 <ItemLink id="import_bus" /> 在綠色子網上將方塊從第一個桶匯入到 [網路儲存](../ae2-mechanics/import-export-storage.md)
2.  綠色子網上唯一的儲存裝置是 <ItemLink id="formation_plane" />，它會放置這些方塊。
3.  該 <ItemLink id="annihilation_plane" /> 在橙色子網上破壞這些方塊，並對它們應用時運。
4.  該 <ItemLink id="storage_bus" /> 在橙色子網上將破壞的結果存入第二個桶。
