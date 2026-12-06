---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "裝配矩陣"
    icon: extendedae:assembler_matrix_frame
categories:
- extended devices
item_ids:
- extendedae:assembler_matrix_frame
- extendedae:assembler_matrix_wall
- extendedae:assembler_matrix_glass
- extendedae:assembler_matrix_pattern
- extendedae:assembler_matrix_crafter
- extendedae:assembler_matrix_speed
---

# 裝配矩陣

<Row>
<BlockImage id="extendedae:assembler_matrix_frame" p:formed="true" p:powered="true" scale="5"></BlockImage>
<BlockImage id="extendedae:assembler_matrix_wall" scale="5"></BlockImage>
<BlockImage id="extendedae:assembler_matrix_glass" scale="5"></BlockImage>
</Row>
<Row>
<BlockImage id="extendedae:assembler_matrix_pattern" scale="5"></BlockImage>
<BlockImage id="extendedae:assembler_matrix_crafter" scale="5"></BlockImage>
<BlockImage id="extendedae:assembler_matrix_speed" scale="5"></BlockImage>
</Row>

裝配矩陣是一個多方塊結構。 它是一個 <ItemLink id="ae2:molecular_assembler" /> 和一個 <ItemLink id="ae2:pattern_provider" />.
它可以同時執行多個合成任務（只要有足夠的 <ItemLink id="ae2:crafting_accelerator" /> 在你的 ME 網路中）並節省網路通道。

## 結構

<GameScene zoom="3" background="transparent" interactive={true}>
  <ImportStructure src="../structure/assembler_matrix.snbt"></ImportStructure>
</GameScene>

它是一個邊長介於 3 到 7 之間的長方體。

- 其邊緣由裝配矩陣框架組成。
- 其表面由裝配矩陣牆壁或裝配矩陣玻璃方塊組成。
- 其內部由裝配矩陣樣板核心、合成核心或速度核心組成。

一個有效的裝配矩陣必須至少包含一個樣板核心和一個合成核心。
它必須完全填滿，不能留空。
當裝配矩陣正確成型並通電後，其框架上的線條會變為藍色。

## 裝配矩陣核心

共有三種不同的裝配矩陣核心。

- 裝配矩陣樣板核心

裝配矩陣僅從其樣板核心中獲取樣板。 每個樣板核心為裝配矩陣提供 36 個樣板欄位。

- 裝配矩陣合成核心

裝配矩陣將接收到的合成任務分配給其合成核心。 每個合成核心可同時執行八個合成任務。

- 裝配矩陣速度核心

它充當 <ItemLink id="ae2:speed_card" /> 用於裝配矩陣。 五個速度核心允許裝配矩陣以全速執行。
安裝超過五個速度核心不會提供額外的速度提升。

## GUI

右鍵點選一個已成型且線上的裝配矩陣可開啟其 GUI。

![GUI](../pic/assembler_matrix.png)

你可以向其中插入或搜尋樣板，並檢視它正在執行多少個合成任務。
