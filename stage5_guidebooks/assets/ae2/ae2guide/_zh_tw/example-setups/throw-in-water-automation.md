---
navigation:
  parent: example-setups/example-setups-index.md
  title: "投水自動化"
  icon: fluix_crystal
---

# 向水投擲類配方的自動化

請注意，由於此裝置使用了 <ItemLink id="pattern_provider" />，它旨在整合到你的 [自動合成](../ae2-mechanics/autocrafting.md)
setup.

某些配方需要將物品拋入水中（不過類似裝置也可用於將物品投擲到其他位置）。
這可以透過一個 <ItemLink id="formation_plane" />, <ItemLink id="annihilation_plane" />以及一些輔助
基礎設施（這本質上是2個改造後的 [管道子網](pipe-subnet.md)).

此配置旨在與 [充電器自動化](charger-automation.md) 以提供 <ItemLink id="charged_certus_quartz_crystal" />.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/throw_in_water.snbt" />

<BoxAnnotation color="#dddddd" min="2 0 1" max="3 1 2">
        (1) 樣板供應器：使用預設配置，並配有相關處理樣板。

        ![福魯伊克斯樣板](../assets/diagrams/fluix_pattern_small.png) ![有瑕芽生樣板](../assets/diagrams/flawed_budding_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1.7 0 1" max="2 1 2">
        (2) 介面：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 .7 1" max="2 1 2">
        （3）成型面板：設定為以物品形式丟棄輸入。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 2 1" max="2 2.3 2">
        （4）ME破壞面板：無可配置的GUI。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 1 1" max="3 1.3 2">
        (5) 儲存匯流排：已過濾為僅接受樣板的產物
        <Row><ItemImage id="fluix_crystal" scale="2" /><BlockImage id="flawless_budding_quartz" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="3.9 0.5 1.5" color="#00ff00">
        連線至主網路和充電器自動化
        <GameScene zoom="3" background="transparent">
          <ImportStructure src="../assets/assemblies/charger_automation.snbt" />
          <IsometricCamera yaw="195" pitch="30" />
        </GameScene>
    </DiamondAnnotation>

  <IsometricCamera yaw="180" pitch="0" />
</GameScene>

## 配置與樣板

* 該 <ItemLink id="pattern_provider" /> (1) 使用預設配置，並配有相關 <ItemLink id="processing_pattern" />
  * 對於 <ItemLink id="fluix_crystal" />來製作，JEI/REI 中的預設配方即可使用：

    ![Fluix Pattern](../assets/diagrams/fluix_pattern.png)

  * 對於 <ItemLink id="flawed_budding_quartz" />，最好直接用 <ItemLink id="quartz_block" />,
    這樣可以避免一個配方的輸入恰好是另一個配方的輸出，導致儲存匯流排無法正確過濾：

    ![Flawed Budding Pattern](../assets/diagrams/flawed_budding_pattern.png)

* 該 <ItemLink id="interface" /> （2）處於其預設配置介面中。
* 該 <ItemLink id="formation_plane" /> （3）設定為以物品形式丟棄輸入。
* 該 <ItemLink id="annihilation_plane" /> （4）沒有GUI，無法配置。
* 該 <ItemLink id="storage_bus" /> (5) 已過濾為僅接受樣板的產物。

## 工作原理

1.  該 <ItemLink id="pattern_provider" /> 將原料推入 <ItemLink id="interface" /> 其側面的綠色子網上的
2.  該介面（預設配置為不儲存任何物品）試圖將其內容推入 [網路儲存](../ae2-mechanics/import-export-storage.md)
3.  綠色子網上唯一的儲存裝置是 <ItemLink id="formation_plane" />，它會將接收到的物品投入水中
4.  該 <ItemLink id="annihilation_plane" /> 在橙色子網路上嘗試拾取剛剛掉落的物品，但無法拾取，因為
    該 <ItemLink id="storage_bus" /> 位於樣板供應器上方（橙色子網路上唯一的儲存）被過濾為僅接受可能合成的結果
5.  這些物品會執行其世界互動轉化。
6.  現在，破壞面板可以拾取其前方的物品，因為儲存匯流排被允許儲存這些物品。
7.  儲存匯流排將合成所得物品存入樣板供應器，並將其返還至網路。
