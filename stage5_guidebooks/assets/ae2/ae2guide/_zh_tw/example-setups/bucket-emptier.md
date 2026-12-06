---
navigation:
  parent: example-setups/example-setups-index.md
  title: "倒空桶"
  icon: minecraft:bucket
---

# 倒空桶

另請參閱 [裝填桶](bucket-filler.md).

請注意，由於此裝置使用了 <ItemLink id="pattern_provider" />，它旨在整合到你的 [自動合成](../ae2-mechanics/autocrafting.md)
setup.

有時，這很不方便，你需要流體本身，卻只能把流體裝在桶裡製作。 有時機器可能會替你完成這項工作
（例如熱力膨脹的流體轉置機），但你可能並不總是擁有能方便地替你完成此工作的模組。 幸運地
原版 Minecraft 有一種稍微不太方便的方法，即 <ItemLink id="minecraft:dispenser" />.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/bucket_emptier.snbt" />

<BoxAnnotation color="#dddddd" min="2 1 0" max="3 2 1">
        (1) 樣板供應器：設定為“有紅石訊號”時鎖定合成並開啟阻擋模式，放入相關的處理樣板。

        <Row>
        ![裝填樣板](../assets/diagrams/water_empty_pattern_small.png)
        ![裝填樣板](../assets/diagrams/lava_empty_pattern_small.png)
        </Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2.1 2 0.1" max="2.9 2.2 0.9">
        (2) 介面：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.1 2 1.1" max="3.9 2.2 1.9">
        （3）儲存匯流排 #1：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="4.05 1.05 0.8" max="4.95 1.95 1">
        （4）ME破壞面板：無可配置的GUI。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.2 1.2 0.8" max="3.8 1.8 1">
        (5) 輸入匯流排：過濾為桶。
        <ItemImage id="minecraft:bucket" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 1.1 0.1" max="3.2 1.9 0.9">
        （6）儲存匯流排 #2：處於預設配置。
  </BoxAnnotation>

<DiamondAnnotation pos="0 1.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="225" pitch="45" />
</GameScene>

## 配置介面

* 該 <ItemLink id="pattern_provider" /> (1) 設定為“有紅石訊號”時鎖定合成並開啟阻擋模式，
  具有相關 <ItemLink id="processing_pattern" />.
  
    ![Charger Pattern](../assets/diagrams/water_empty_pattern.png)
    ![Charger Pattern](../assets/diagrams/lava_empty_pattern.png)

* 該 <ItemLink id="interface" /> （2）處於其預設配置介面中。
* 第一個 <ItemLink id="storage_bus" /> (3) 處於其預設配置。
* 該 <ItemLink id="annihilation_plane" /> （4）沒有GUI，無法配置。
* 該 <ItemLink id="import_bus" /> (5) 過濾為桶。
  <ItemImage id="minecraft:bucket" scale="2" />
* 第二個 <ItemLink id="storage_bus" /> (6) 處於預設配置。

## 工作原理

1. 該 <ItemLink id="pattern_provider" /> 將原料推入 <ItemLink id="interface" />.
   （實際上，作為一種最佳化，它會直接透過儲存匯流排推送，就像儲存匯流排是供能器面的延伸一樣。 物品實際上從未進入介面。）
2. 透過 [管道子網](pipe-subnet.md#providing-to-multiple-places),
   桶最終進入 <ItemLink id="minecraft:dispenser" />.
3. 該 <ItemLink id="minecraft:comparator" /> 檢測到補給器中的桶，因此同時為補給器供能並鎖定
   該 <ItemLink id="pattern_provider" />.
4. 發射器將桶中的流體倒出，其內部現在有一個空桶。
5. 該 <ItemLink id="import_bus" /> 將空桶從發射器中抽出，並透過
   <ItemLink id="storage_bus" /> 進入樣板供應器，將其返回主網路。
6. 比較器檢測到補給器是空的，解鎖供應器。