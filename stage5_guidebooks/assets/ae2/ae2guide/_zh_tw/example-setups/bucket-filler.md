---
navigation:
  parent: example-setups/example-setups-index.md
  title: "裝填桶"
  icon: minecraft:water_bucket
---

# 裝填桶

另請參閱 [倒空桶](bucket-emptier.md).

請注意，由於此裝置使用了 <ItemLink id="pattern_provider" />，它旨在整合到你的 [自動合成](../ae2-mechanics/autocrafting.md)
setup.

有時，生活會不方便，你需要一桶流體而不是流體本身。 有時機器可能會替你完成這項工作
（例如熱力膨脹的流體轉置機），但你可能並不總是擁有能方便地替你完成此工作的模組。 幸運地
原版 Minecraft 有一種稍微不太方便的方法，即 <ItemLink id="minecraft:dispenser" />.

**請注意，你通常不需要這樣做，因為
[樣板編碼終端](../items-blocks-machines/terminals.md#pattern-encoding-terminal) 允許你使用流體本身在
一個合成配方而不是一個桶。**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/bucket_filler.snbt" />

<BoxAnnotation color="#dddddd" min="2 1 0" max="3 2 1">
        （1）樣板供應器：設定為“有紅石訊號”時鎖定合成，並帶有相關的處理樣板。

        <Row>
        ![裝填樣板](../assets/diagrams/water_fill_pattern_small.png)
        ![裝填樣板](../assets/diagrams/lava_fill_pattern_small.png)
        </Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 1.1 0.1" max="3.2 1.9 0.9">
        (2) 介面：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.1 1.1 0.8" max="3.9 1.9 1">
        （3）儲存匯流排 #1：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="4.05 1.05 0.8" max="4.95 1.95 1">
        （4）成型面板：使用反相卡過濾以將桶列入黑名單。
        <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.2 2 1.2" max="3.8 2.2 1.8">
        （5）輸入匯流排：使用反相卡過濾以將桶列入黑名單。
        <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2.1 2 0.1" max="2.9 2.2 0.9">
        （6）儲存匯流排 #2：處於預設配置。
  </BoxAnnotation>

<DiamondAnnotation pos="0 1.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="225" pitch="45" />
</GameScene>

## 配置介面

* 該 <ItemLink id="pattern_provider" /> （1）設定為“有紅石訊號”時鎖定合成，並帶有相關的 <ItemLink id="processing_pattern" />.
  
    ![Charger Pattern](../assets/diagrams/water_fill_pattern.png)
    ![Charger Pattern](../assets/diagrams/lava_fill_pattern.png)

* 該 <ItemLink id="interface" /> （2）處於其預設配置介面中。
* 第一個 <ItemLink id="storage_bus" /> (3) 處於其預設配置。
* 該 <ItemLink id="formation_plane" /> （4）使用反相卡過濾以將桶列入黑名單。
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
* 該 <ItemLink id="import_bus" /> （5）使用反相卡過濾以將桶列入黑名單。
  <Row><ItemImage id="minecraft:bucket" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
* 第二個 <ItemLink id="storage_bus" /> (6) 處於預設配置。

## 工作原理

1. 該 <ItemLink id="pattern_provider" /> 將原料推入 <ItemLink id="interface" />.
   （實際上，作為一種最佳化，它直接透過儲存匯流排和成型面板推入，就像它們是供應器表面的延伸一樣。 物品實際上從未進入介面。）
2. 透過 [管道子網](pipe-subnet.md#providing-to-multiple-places) 和 <ItemLink id="formation_plane" />,
   桶最終進入 <ItemLink id="minecraft:dispenser" /> 流體由成型面板放置。
3. 該 <ItemLink id="minecraft:comparator" /> 檢測到補給器中的桶，因此同時為補給器供能並鎖定
   該 <ItemLink id="pattern_provider" />.
4. 補給器用桶舀起流體，它現在本身持有一個裝滿的桶。
5. 該 <ItemLink id="import_bus" /> 將裝滿的水桶從發射器中拉出，並透過
   <ItemLink id="storage_bus" /> 進入樣板供應器，將其返回主網路。
6. 比較器檢測到補給器是空的，解鎖供應器。
