---
navigation:
  parent: aae_intro/aae_intro-index.md
  title: "高階樣板編碼器"
  icon: advanced_ae:adv_pattern_encoder
categories:
  - advanced items
item_ids:
  - advanced_ae:adv_pattern_encoder
  - advanced_ae:adv_processing_pattern
---

# 高階樣板編碼器

為了教導 ME 高階樣板供應器將你的物品傳送到哪裡，需要一種特殊的裝置來編碼該
資訊。 你可以手持它右鍵點選以開啟其 GUI。

<ItemImage id="advanced_ae:adv_pattern_encoder" scale="4"></ItemImage>

已編碼的處理樣板可以放入左側欄位，它將被解碼，然後所有原始原料
顯示在列表中。

![PEGui1](../pic/ape_pattern.png)

每一行都包含一組按鈕，代表原料可以傳送到的所有可能的方塊面，
傳送到。 將選擇保留在“A”按鈕上，會將它傳送到任何直接連線到
樣板供應器，而選擇特定的面將強制物品插入到該位置。 重要的是要
請注意，高階樣板只能被 <ItemLink id="advanced_ae:adv_pattern_provider" /> 並且將
如果在其他型別的樣板供應器中使用，其行為將類似於普通樣板。
此外，如果單個物品無法插入到指定面，則不會有物品進行定向插入，並且
將應用標準樣板供應器行為。