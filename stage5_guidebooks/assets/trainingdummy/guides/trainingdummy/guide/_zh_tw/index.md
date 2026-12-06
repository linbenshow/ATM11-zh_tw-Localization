---
navigation:
  title: "訓練用假人"
  position: 0
item_ids:
  - trainingdummy:dummy_spawner
---

# 訓練用假人

一個可配置的戰鬥假人，用於測試傷害、裝備和模組——把它放下來，擊打它，然後檢視
數字。

---

## 入門指南

<div alignItems="center" fullWidth={true}>
<ItemImage id="trainingdummy:dummy_spawner" scale="2.5" />
<GameScene zoom="4">
  <Entity id="trainingdummy:dummy" />
</GameScene>
</div>

- **放置** 在地面上放置一個假人刷怪箱即可召喚假人。

- **攻擊它** 用任何東西擊打它即可看到傷害數字，以聊天訊息或螢幕顯示（可配置）。

- **用木棍右鍵點選** 來開啟它的介面（盔甲、飾品、生命值、顯示設定）。

- **用木棍擊打它** 將其移除——它會掉落一個可以重新放置的生怪磚。

- **重新命名它** （用鐵砧和命名牌），可以讓它獲得真實Minecraft玩家的皮膚。

- **單獨放置一個已裝載的假人刷怪刷怪箱** 放在任意合成格中即可重置其生命值/名稱/
  顯示設定，但會保留它記住的裝備。

---

## 傷害顯示

Each dummy can show its incoming damage as **Total**, **DPS**, or **Per Hit** - set per dummy,
not globally.

每次擊打還會標註傷害型別（火、冰凍、炸藥、閃電、魔法），只要它
不是普通的物理傷害。

---

## 誘餌魚餌

將餌釣誘餌放在假人的主手中，可以讓附近的敵對生物以它為目標，而不是你。

<Column alignItems="center" fullWidth={true}>
<ItemImage id="trainingdummy:lure_bait" scale="2.5" />
</Column>

---

## 計分板模型

一種變體，記錄其承受的單次最大傷害，並將其排入 **本地** 前十名
排行榜（如果伺服器啟用，還會有每週 **全域性** 排行榜（以及伺服器啟用時的每週全球排行榜）。 用假人刷怪箱合成它
和一顆鑽石。

完整詳情請見 [計分板模型](scoreboard.md) page.

---

## 彩蛋

模組中隱藏著一些驚喜——某些假人暱稱，甚至還有一個物品的小把戲，能夠做到
一些特別的東西。 我們不會在此劇透，但你可以在以下位置找到列表：
[彩蛋](easter-eggs.md) page.
