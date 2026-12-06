---
navigation:
  parent: example-setups/example-setups-index.md
  title: "加工自動化"
  icon: logic_processor
---

# 處理器生產的自動化

有許多自動化 [處理器](../items-blocks-machines/processors.md)，而這只是其中一種。

這種通用佈局可以使用任何型別的物品物流管道或導管或管道，無論該模組將其稱為什麼，因為
只要你可以過濾它。

![工藝流程圖](../assets/diagrams/processor_flow_diagram.png)

以下是僅使用 AE2 完成此操作的詳細方法，使用 [“管道”子網](pipe-subnet.md).

請注意，由於此裝置使用了 <ItemLink id="pattern_provider" />，它旨在整合到你的 [自動合成](../ae2-mechanics/autocrafting.md)
setup. 如果你只想單獨自動化一臺處理器，可以將樣板供應器替換為另一個桶，並直接將原料放入上方的桶中。

這恰好是向後相容的
與以前的 AE2 版本，因為即使 <ItemLink id="inscriber" /> 是分面的，管道子網仍然會向……插入並
從正確的面提取物品。

## 樣板編碼淺析

通常， [樣板](../items-blocks-machines/patterns.md) 你需要編碼 **將與你在 JEI 中看到的不符**，或者當你點選 + 按鈕時 JEI 輸出的內容。
在這種情況下，JEI 將輸出 2 個獨立的樣板，一個用於印製元件，另一個用於最終組裝，並且印製的
元件樣板將包含一個 [壓印模具](../items-blocks-machines/presses.md). 這不是我們想要的，因為這不是該裝置將會執行的操作。 我們需要1個樣板，它
輸入原材料並輸出成品處理器，並且由於壓印器已經在壓印機中，我們不應將其放入樣板中。

---

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/processor_automation.snbt" />

  <BoxAnnotation color="#dddddd" min="5 1 0" max="6 2 1" thickness=".05">
        (1) 樣板供應器：使用預設配置，並配有相關處理樣板。

        <Row>
            ![邏輯樣板](../assets/diagrams/logic_pattern_small.png)
            ![計算樣板](../assets/diagrams/calculation_pattern_small.png)
            ![工程樣板](../assets/diagrams/engineering_pattern_small.png)
        </Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4.7 2 0" max="5 3 1" thickness=".05">
        (2) 儲存匯流排 #1：處於預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="4.3 2 1" thickness=".05">
        (3) 輸出匯流排 #1：過濾為矽。裝有 2 張加速卡
        <Row><ItemImage id="silicon" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="4.3 3 1" thickness=".05">
        (4) 輸出匯流排 #2：過濾為金錠。裝有 2 張加速卡
        <Row><ItemImage id="minecraft:gold_ingot" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="4.3 4 1" thickness=".05">
        (5) 輸出匯流排 #3：過濾為賽特斯石英水晶。裝有 2 張加速卡
        <Row><ItemImage id="certus_quartz_crystal" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 6 0" max="4.3 5 1" thickness=".05">
        (6) 輸出匯流排 #4：過濾為鑽石。裝有 2 張加速卡
        <Row><ItemImage id="minecraft:diamond" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 0" max="2 2 1" thickness=".05">
        (7) 輸出匯流排 #5：過濾為紅石粉。裝有 2 張加速卡
        <Row><ItemImage id="minecraft:redstone" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="3 2 1" thickness=".05">
        (8) 壓印機 #1：處於預設配置。裝有矽壓印模板和4張加速卡
        <Row><ItemImage id="silicon_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 3 0" max="3 4 1" thickness=".05">
        (9) 壓印機 #2：處於預設配置。裝有邏輯壓機和4張加速卡
        <Row><ItemImage id="logic_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="3 5 1" thickness=".05">
        (10) 壓印機 #3：處於預設配置。裝有計算衝壓機和4張加速卡
        <Row><ItemImage id="calculation_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="3 6 1" thickness=".05">
        (11) 壓印機 #4：處於預設配置。裝有工程衝床和4張加速卡
        <Row><ItemImage id="engineering_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 0" max="1 3 1" thickness=".05">
        (12) 壓印機 #5：處於預設配置。裝有4張加速卡
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 2 0" max="3 1 1" thickness=".05">
        (13) 輸入匯流排 #1：處於其預設配置。裝有 2 張加速卡
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 4 0" max="3 3 1" thickness=".05">
        (14) 輸入匯流排 #2：處於其預設配置。裝有 2 張加速卡
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 5 0" max="3 4 1" thickness=".05">
        (15) 輸入匯流排 #3：處於其預設配置。裝有 2 張加速卡
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 6 0" max="3 5 1" thickness=".05">
        (16) 輸入匯流排 #4：處於其預設配置。裝有 2 張加速卡
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 3 0" max="1 3.3 1" thickness=".05">
        (17) 儲存匯流排 #2：處於預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1.7 0" max="1 2 1" thickness=".05">
        (18) 儲存匯流排 #3：處於其預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 0" max="0.7 3 1" thickness=".05">
        (19) 輸入匯流排 #5：處於其預設配置。裝有 2 張加速卡
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="5 0.7 0" max="6 1 1" thickness=".05">
        (20) 儲存匯流排 #4：處於其預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.3 2.7 0.3" max="3.7 3 0.7" thickness=".05">
        石英纖維為所有 3 臺壓印器供電，因為壓印器的作用類似於線纜，因此可以傳輸能量
  </BoxAnnotation>

<DiamondAnnotation pos="7 1.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="185" pitch="5" />
</GameScene>

## 配置介面

* 該 <ItemLink id="pattern_provider" /> (1) 使用預設配置，並配有相關 <ItemLink id="processing_pattern" />.
  請注意，樣板直接從原材料加工到成品處理器，並且它們不會 **NOT** 包含 [壓印模具](../items-blocks-machines/presses.md).

  ![邏輯樣板](../assets/diagrams/logic_pattern.png)
  ![計算樣板](../assets/diagrams/calculation_pattern.png)
  ![工程樣板](../assets/diagrams/engineering_pattern.png)

* 該 <ItemLink id="storage_bus" /> (2, 17, 18, 20) 處於其預設配置。
* 該 <ItemLink id="export_bus" /> (3–7) 已過濾為對應的原料。 它們有 2 個 <ItemLink id="speed_card" />.
    <Row>
      <ItemImage id="silicon" scale="2" />
      <ItemImage id="minecraft:gold_ingot" scale="2" />
      <ItemImage id="certus_quartz_crystal" scale="2" />
      <ItemImage id="minecraft:diamond" scale="2" />
      <ItemImage id="minecraft:redstone" scale="2" />
    </Row>
* 該 <ItemLink id="import_bus" /> (13–16, 19) 處於其預設配置。 它們有 2 個 <ItemLink id="speed_card" />.
* 該 <ItemLink id="inscriber" /> 處於其預設配置。 它們帶有相關的 [壓印模具](../items-blocks-machines/presses.md),
   和 4 <ItemLink id="speed_card" />.
   <Row>
     <ItemImage id="silicon_press" scale="2" />
     <ItemImage id="logic_processor_press" scale="2" />
     <ItemImage id="calculation_processor_press" scale="2" />
     <ItemImage id="engineering_processor_press" scale="2" />
   </Row>

## 工作原理

1. 該 <ItemLink id="pattern_provider" /> 將原料推入桶中。
2. 第一個 [管道子網](pipe-subnet.md) （橙色）抽取矽單質、紅石粉以及對應處理器的原料
   （金錠、賽特斯石英水晶或鑽石）從木桶中取出，並將它們放入相關的 <ItemLink id="inscriber" />.
3. 前四個 <ItemLink id="inscriber" /> 製作 <ItemLink id="printed_silicon" />，以及 <ItemLink id="printed_logic_processor" />,
   <ItemLink id="printed_calculation_processor" />，或 <ItemLink id="printed_engineering_processor" />.
4. 第二和第三 [管道子網](pipe-subnet.md) （綠色）從前四個中取出印刷電路板 <ItemLink id="inscriber" />
    並將它們放入第五個，即最後的總裝 <ItemLink id="inscriber" />.
5. 第五個 <ItemLink id="inscriber" /> 組裝 [處理器](../items-blocks-machines/processors.md).
6. 第四個 [管道子網](pipe-subnet.md) （紫色）將處理器放入樣板供應器，使其返回主網路。