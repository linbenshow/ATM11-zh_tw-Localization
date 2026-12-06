---
item_ids:
  - auroral:ender_bloom
  - auroral:aurora_ender_shard
navigation:
  title: 終界花
  icon: auroral:aurora_ender_shard
  parent: index.md
  position: 33
---

# <Color id="gold">終界花</Color>

<Column alignItems="center" fullWidth={true}>
  <ItemImage id="ender_bloom" scale="2" />

  沾染終界之力的極光花近親——紫意幽微、躁動不安，也是可再生的終界珍珠來源。
</Column>

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">培育方式</Color>
</Column>

終界花不會自行生成。若要取得：

1. 於極光事件期間尋找或種植一株<ItemLink id="aurora_bloom" />。
2. 手持**終界珍珠**右鍵點擊該花朵。
3. 極光花將轉化為相同生長階段的終界花，同時消耗該顆終界珍珠。

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">持久性</Color>
</Column>

與極光花不同，終界花會**永久留存**。它們不會在日出時枯萎，極光結束後也會繼續存在。

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">生長條件</Color>
</Column>

終界花僅在種植於以下方塊上時才會推進生長階段：

* <ItemLink id="shimmer_soil" />
* **終界石**

種植於其他支撐方塊上時，它雖能無限期存活，但會停留在放置時的階段。除非種植於上述方塊上，否則骨粉也無法對其生效。

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">採收</Color>
</Column>

在**任何**階段破壞終界花都會掉落一株終界花物品（重新種植時固定從階段 0 開始）。

於階段 3 破壞時，**還會額外**掉落：

* 1 個<ItemLink id="aurora_ender_shard" />
* **5% 機率**額外掉落一株終界花

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">極光終界碎片</Color>
</Column>

<Row>
  <ItemImage id="aurora_ender_shard" />
  ### <Color id="aqua">可再生終界珍珠</Color>
</Row>

兩個極光終界碎片可以合成回一顆終界珍珠。一座成熟的終界花農場便能成為源源不絕的終界珍珠來源。

<RecipeFor id="ender_pearl_from_shards" />
