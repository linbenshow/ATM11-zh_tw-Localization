---
item_ids:
  - auroral:aurora_bloom
  - auroral:aurora_bloom_decorative
  - auroral:frozen_petals
navigation:
  title: 極光花
  icon: auroral:frozen_petals
  parent: index.md
  position: 30
---

# <Color id="gold">極光花</Color>

<Column alignItems="center" fullWidth={true}>
  <ItemImage id="aurora_bloom" scale="2" />

  極光期間於雪地上自然綻放的魔法花朵。它是<ItemLink id="frozen_petals" />的來源，也是通往本模組大多數內容的起點。
</Column>

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">尋找極光花</Color>
</Column>

極光期間，極光花會自然生成於寒冷生態域的地表，並經歷**四個階段**才完全成熟。極光結束後殘留的花朵會在日出時枯萎。

可生成與存活的有效表面：

* 積雪層（前提是下方的方塊本身也是有效的雪地表面，避免積雪融化後花朵懸留在泥土或石頭上）
* 雪塊
* 粉雪（詳見下方說明）
* 冰、冰磚與藍冰（結冰海洋表面亦適用）
* <ItemLink id="shimmering_ice" />

<Row>
  <ItemImage id="aurora_bloom" />
  ### <Color id="aqua">含雪極光花</Color>
</Row>

當極光花放置在**積雪層**上或生成於**粉雪**中時，會記住原本的雪地類型。破壞或枯萎時，原地會恢復成原本的雪——積雪層會變回積雪層，粉雪會變回粉雪。被埋住的花朵會在上方飄散淡淡的雪花粒子，即使上方堆積了更多積雪也依然找得到。

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">採收</Color>
</Column>

破壞完全成熟（階段 3）的極光花會掉落：

* <ItemLink id="frozen_petals" />（搭配幸運附魔可掉落 1 至 4 個）
* **活體極光花**本身，供你重新種植
* 額外 **15% 機率**多掉落一株活體極光花

破壞尚未成熟的花朵不會有任何掉落——耐心等待必有回報。

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">保存極光花（絲綢之觸）</Color>
</Column>

使用帶有**絲綢之觸**的工具採集完全成熟的極光花，會獲得**裝飾用極光花**而非冰凍花瓣。裝飾用變體具備以下特點：

* 日出時永不枯萎——可永久留存
* 始終保持階段 3 的盛開外觀
* 可放入**花盆**中展示
* 破壞時會掉落自身，方便在任何地方擺設

這是在沒有極光的環境下保存極光花的唯一方法。

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">冰凍花瓣的用途</Color>
</Column>

* **基礎藥水** — 可像地獄疙瘩一樣，在任何釀造台中將水瓶釀造為基礎藥水
* <ItemLink id="cold_brewing_stand" /> — 與微光鋼錠合成
* <ItemLink id="glow_leek_seeds" /> — 與小麥種子合成
* <ItemLink id="frosted_cookies" /> — 散發魔法微光的美味點心
* <ItemLink id="aurora_shard" /> — 於冰川祭盆中消耗 1 級靈氣注魔取得

<RecipeFor id="glow_leek_seeds" />

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">終界轉化</Color>
</Column>

<Row>
  <ItemImage id="aurora_ender_shard" />
  ### <Color id="aqua">以終界珍珠右鍵點擊</Color>
</Row>

手持**終界珍珠**右鍵點擊極光花，可將其轉化為相同生長階段的<ItemLink id="ender_bloom" />，並消耗該顆終界珍珠。完整生長週期請見[終界花](ender_bloom.md)。
