---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "ME閾值發信器"
    icon: extendedae:threshold_level_emitter
categories:
- extended devices
item_ids:
- extendedae:threshold_level_emitter
---

# ME閾值發信器

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../structure/cable_threshold_level_emitter.snbt"></ImportStructure>
</GameScene>

它的工作原理類似於復位-置位鎖存器。 當網路中的物品數量少於
下限閾值時，它會關閉紅石訊號；當數量大於上限閾值時，它會開啟訊號。

例如，假設下限閾值設定為100，上限閾值設定為150。

起初，網路是空的，因此發射端處於未啟用狀態。

當物品數量增至 150 以上時，發射端傳送紅石訊號。

當數量降至 150 以下時，發射端繼續傳送訊號。

當數量降至 100 以下時，發射端關閉。
