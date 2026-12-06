---
navigation:
  parent: example-setups/example-setups-index.md
  title: "紫水晶自動化"
  icon: minecraft:amethyst_shard
---

# 紫水晶種植

雖然 <ItemLink id="growth_accelerator" /> 對紫水晶有效，通常的過濾方法 [賽特斯芽](../items-blocks-machines/budding_certus.md)
使用 <ItemLink id="annihilation_plane" /> 對紫晶芽無效。 與掉落
<ItemLink id="certus_quartz_dust" />，未成熟的紫晶芽不會掉落任何物品，所以ME破壞面板總是會破壞它們
因為網路總是可以儲存“空”。

解決方法是給破壞面板附魔絲綢之觸。 那麼未成熟的紫晶芽 *會* 掉落物品
（實體芽方塊的各種生長階段），因此可以被過濾。

該 <ItemLink id="minecraft:amethyst_cluster" /> 必須再由一個 <ItemLink id="formation_plane" />，隨後被
re-broken by an <ItemLink id="annihilation_plane" /> 沒有絲綢之觸時，無法獲取 <ItemLink id="minecraft:amethyst_shard" />.

請注意，由於紫水晶簇的方向性，在成型面板的正對面必須有一個實心方塊面。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/amethyst_farm.snbt" />

  <BoxAnnotation color="#dddddd" min="2.7 1 1" max="3 2 2">
        (1) ME破壞面板 #1：沒有GUI可供配置，但附魔了絲綢之觸。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1 1" max="2.3 2 2">
        (2) 成型面板：過濾為紫水晶簇。
        <ItemImage id="minecraft:amethyst_cluster" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 0.7 1" max="2 1 2">
        (3) 破壞面板 #2：沒有圖形介面可供配置，但可以被附魔時運。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 1" max="1.3 1 2">
        (4) 儲存匯流排 #1：過濾為紫水晶碎片。
        <ItemImage id="minecraft:amethyst_shard" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 .7" max="1 1 1">
        (5) 儲存匯流排 #2：過濾為紫水晶碎片。優先順序設定得比你的主儲存更高。
        <ItemImage id="minecraft:amethyst_shard" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="0 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 第一個 <ItemLink id="annihilation_plane" /> (1) 沒有圖形介面且無法配置，但必須附魔絲綢之觸。
* 該 <ItemLink id="formation_plane" /> (2) is filtered to <ItemLink id="minecraft:amethyst_cluster" />.
* 第二個 <ItemLink id="annihilation_plane" /> (3) 沒有圖形介面且無法配置，但可以被附魔時運。
* 第一個 <ItemLink id="storage_bus" /> (4) is filtered to <ItemLink id="minecraft:amethyst_shard" />.
* 第二個 <ItemLink id="storage_bus" /> (5) is filtered to <ItemLink id="minecraft:amethyst_shard" />，並且其
  [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 設定得高於你的主儲存。

## 工作原理

1. 第一個 <ItemLink id="annihilation_plane" /> 嘗試破壞前方的物體，但只能破壞 <ItemLink id="minecraft:amethyst_cluster" />
    因為該子網上唯一的儲存是 <ItemLink id="formation_plane" />，過濾為紫水晶簇。 這之所以有效，是因為
該面板必須附魔絲綢之觸，否則它將無法破壞未成熟的芽，因為它們不會掉落任何東西。
2. 該 <ItemLink id="formation_plane" /> 將紫水晶簇放置在相對的方塊上。
3. 第二個 <ItemLink id="annihilation_plane" /> 破壞紫水晶簇，產生 <ItemLink id="minecraft:amethyst_shard" />.
4. 第一個 <ItemLink id="storage_bus" /> 將碎片儲存在桶中。 這在技術上不需要過濾，因為唯一的
第二個破壞面板應該遇到的物體是完全成熟的簇。
5. 第二個 <ItemLink id="storage_bus" /> 讓主網路能夠訪問桶中所有的紫水晶碎片。 它被設定為
高 [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 以便紫水晶碎片優先
放回桶中，而不是存入你的主儲存。
