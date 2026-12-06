---
navigation:
  parent: example-setups/example-setups-index.md
  title: "高階賽特斯農場"
  icon: certus_quartz_crystal
  position: 120
---

# 高階賽特斯農場

這基本上就是 [半自動賽特斯農場](semiauto-certus-farm.md)，但它已完全整合到你的
ME系統。

不再需要囤積大量的含苞方塊並每隔一段時間手動重新整理，
此裝置使用 [自動充電](charger-automation.md) 和 [投水自動化](throw-in-water-automation.md)
自動執行此操作。

參見 [賽特斯石英生長](../ae2-mechanics/certus-growth.md) 關於預計速度。

**這是一個複雜的結構，有些東西藏在其他東西后面，請旋轉視角從各個角度檢視**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/advanced_certus_farm.snbt" />

  <BoxAnnotation color="#ddaaaa" min="3.7 2 1" max="4 3 2">
        (1) ME破壞面板 #1：沒有可配置的圖形介面，但可以附魔時運。
  </BoxAnnotation>

  <BoxAnnotation color="#ddaaaa" min="2 2 1.7" max="3 3 2">
        (2) 儲存匯流排 #1：過濾為賽特斯石英水晶。
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 2.5 1.5" color="#ff0000">
    簇破壞子網
  </DiamondAnnotation>

  <BoxAnnotation color="#aaddaa" min="3.7 1 1" max="4 2 2">
        (3) ME破壞面板 #2：沒有可配置的圖形介面，但附魔了絲綢之觸。
  </BoxAnnotation>

  <BoxAnnotation color="#aaddaa" min="2 1 1.7" max="3 2 2">
        (4) 儲存匯流排 #2：已過濾為賽特斯石英方塊。
        <BlockImage id="quartz_block" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 1.5 1.5" color="#00ff00">
    賽特斯方塊破壞子網
  </DiamondAnnotation>

  <BoxAnnotation color="#ffddaa" min="4 0.7 1" max="5 1 2">
        (5) 成型面板：處於預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#ffddaa" min="2 0.7 2" max="3 1 3">
        (6) 輸入匯流排：已過濾為有瑕的賽特斯石英母巖。
        <BlockImage id="flawed_budding_quartz" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 0.5 1.5" color="#ddcc00">
    母巖放置子網
  </DiamondAnnotation>

  <BoxAnnotation color="#aaaadd" min="1.7 2 2" max="2 3 3">
        (7) 儲存匯流排 #3：過濾為賽特斯石英水晶。優先順序設定得高於你的主儲存。
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#aaaadd" min="2 1 2" max="3 2 3">
        (8) 介面：設定為自身保留1個有瑕的賽特斯石英母巖，持有一張合成卡片。
        <Row><BlockImage id="flawed_budding_quartz" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="1.5 0.5 0" color="#00ff00">
        通往主網路、充電器自動化和投水自動化
        <Row>
        <GameScene zoom="3" background="transparent">
          <ImportStructure src="../assets/assemblies/charger_automation.snbt" />
          <IsometricCamera yaw="195" pitch="30" />
        </GameScene>
        <GameScene zoom="3" background="transparent">
          <ImportStructure src="../assets/assemblies/throw_in_water.snbt" />
          <IsometricCamera yaw="195" pitch="30" />
        </GameScene>
        </Row>
    </DiamondAnnotation>

  <IsometricCamera yaw="165" pitch="5" />
</GameScene>

## 配置介面

### 簇破壞機：

* 第一個 <ItemLink id="annihilation_plane" /> (1) 沒有圖形介面且無法配置，但可以附魔時運。
* 第一個 <ItemLink id="storage_bus" /> (2) is filtered to <ItemLink id="certus_quartz_crystal" />.

### 賽特斯方塊破壞機：

* 第二個 <ItemLink id="annihilation_plane" /> (3) 沒有圖形介面且無法配置，但必須附魔絲綢之觸。
* 第二個 <ItemLink id="storage_bus" /> (4) is filtered to <ItemLink id="quartz_block" />.

### 母巖放置器：

* 該 <ItemLink id="formation_plane" /> （5）處於其預設配置介面中。
* 該 <ItemLink id="import_bus" /> (6) is filtered to <ItemLink id="flawed_budding_quartz" />.

### 在主網路上：

* 第三個 <ItemLink id="storage_bus" /> (7) is filtered to <ItemLink id="certus_quartz_crystal" />，並且其
  [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 設定得高於你的主儲存。
* 該 <ItemLink id="interface" /> (8) 被設定為在其自身內保留 1 個有瑕的賽特斯石英母巖，並且有一個 <ItemLink id="crafting_card" />.

## 工作原理

### 簇破壞機：

簇破壞子網的工作原理與 [簡易賽特斯農場](simple-certus-farm.md).

1. 該 <ItemLink id="annihilation_plane" /> 嘗試破壞前方的物體，但只能破壞 <ItemLink id="quartz_cluster" />
   因為該子網上唯一的儲存是 <ItemLink id="storage_bus" />，過濾為 <ItemLink id="certus_quartz_crystal" />.
2. 該 <ItemLink id="storage_bus" /> 將賽特斯石英水晶儲存在桶中。

### 賽特斯方塊破壞機

賽特斯方塊破壞子網用於在枯竭的母巖變成普通的 <ItemLink id="quartz_block" />.
它的工作原理與簇破壞機類似。

1. 該 <ItemLink id="annihilation_plane" /> 嘗試破壞前方的物體，但只能破壞 <ItemLink id="quartz_block" />
   因為該子網上唯一的儲存是 <ItemLink id="storage_bus" />，過濾為 <ItemLink id="quartz_block" />. 
   該平面必須帶有絲綢之觸附魔，這樣母巖被破壞時才不會降級，平面也就不會提前將其破壞。
2. 該 <ItemLink id="storage_bus" /> 將賽特斯石英方塊儲存在 <ItemLink id="interface" />，允許
   [投水自動化](throw-in-water-automation.md) 以使用它來製造一個新的 <ItemLink id="flawed_budding_quartz" />.

### 母巖放置器

母巖放置器子網用於放置一個新的 <ItemLink id="flawed_budding_quartz" /> 當破壞子網破壞那個舊的耗盡晶體時。

1. 該 <ItemLink id="import_bus" /> 從 <ItemLink id="interface" /> 進入 [網路儲存](../ae2-mechanics/import-export-storage.md)
2. 該子網上唯一的儲存是 <ItemLink id="formation_plane" />，它會放置母巖。

### 在主網路上

* 該 <ItemLink id="storage_bus" /> 為主網路（以及 [自動充電](charger-automation.md))提供對桶內所有賽特斯石英水晶的訪問許可權。 它被設定為
  高 [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 以便賽特斯石英水晶被優先
  放回桶中，而不是存入你的主儲存。
* 該 <ItemLink id="interface" /> 給予母巖放置器子網訪問許可權，以訪問 <ItemLink id="flawed_budding_quartz" />，以及
    為賽特斯方塊破壞子網路提供了一種將已耗盡的方塊放回主網路的方法。 該
    <ItemLink id="crafting_card" /> 允許該介面從主網路請求新的母巖方塊 [自動合成](../ae2-mechanics/autocrafting.md).