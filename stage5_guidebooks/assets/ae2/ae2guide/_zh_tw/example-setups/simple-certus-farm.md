---
navigation:
  parent: example-setups/example-setups-index.md
  title: "簡易賽特斯農場"
  icon: certus_quartz_crystal
  position: 110
---

# 簡易賽特斯農場

正如在 [賽特斯石英生長](../ae2-mechanics/certus-growth.md)，自動化 <ItemLink id="certus_quartz_crystal" />
收穫涉及 <ItemLink id="annihilation_plane" /> 和 <ItemLink id="storage_bus" />. 
<ItemLink id="growth_accelerator" /> 被用於極大地加速賽特斯石英晶芽的生長，然後平面
破壞完全成熟的 <ItemLink id="quartz_cluster" />. 它們透過利用非成熟
賽特斯石英簇會掉落 <ItemLink id="certus_quartz_dust" /> 而不是什麼都不掉落。

這個農場可以完全自動執行，配合 <ItemLink id="flawless_budding_quartz" />，但帶有瑕疵、裂口和受損的
賽特斯石英母巖，你必須手動更換母巖。 或者，如 [半自動賽特斯農場](semiauto-certus-farm.md)
和 [高階賽特斯農場](advanced-certus-farm.md)，自動。

參見 [賽特斯石英生長](../ae2-mechanics/certus-growth.md) 關於預計速度。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/simple_certus_farm.snbt" />

  <BoxAnnotation color="#dddddd" min="3.7 1 1" max="4 2 2">
        (1) ME破壞面板：沒有GUI可供配置，但可以附魔時運。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 1" max="3.3 2 2">
        (2) 儲存匯流排 #1：過濾為賽特斯石英水晶。
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 .7" max="2 2 1">
        (3) 儲存匯流排 #2：過濾為賽特斯石英水晶。優先順序設定得比主儲存更高。
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="1 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 第一個 <ItemLink id="annihilation_plane" /> (1) 沒有GUI且無法配置，但可以附魔時運。
* 第一個 <ItemLink id="storage_bus" /> (2) is filtered to <ItemLink id="certus_quartz_crystal" />.
* 第二個 <ItemLink id="storage_bus" /> (3) is filtered to <ItemLink id="certus_quartz_crystal" />，並且其
  [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 設定得比主儲存更高。

## 工作原理

1. 該 <ItemLink id="annihilation_plane" /> 嘗試破壞前方的物體，但只能破壞 <ItemLink id="quartz_cluster" />
   因為該子網上唯一的儲存是 <ItemLink id="storage_bus" />，過濾為 <ItemLink id="certus_quartz_crystal" />.
4. 第一個 <ItemLink id="storage_bus" /> 將賽特斯石英水晶儲存在桶中。
5. 第二個 <ItemLink id="storage_bus" /> 允許主網路訪問桶中的所有賽特斯石英水晶。 它被設定為
   高 [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 以便賽特斯石英水晶被優先
   放回桶中，而不是存入你的主儲存。
