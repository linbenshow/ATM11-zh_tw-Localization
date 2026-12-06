---
navigation:
  title: "紅石位粒"
  icon: "redstone_bit"
  position: 2
item_ids:
  - little_big_redstone:redstone_bit
---

# 紅石位粒

<FloatingColumn align="right">
	<PaddedBox left="5">
		<Recipe id="little_big_redstone:redstone_bit" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<ItemImage id="redstone_bit" scale="2" />
</FloatingColumn>

紅石位粒可建立用以連線埠的導線。[邏輯元件](logic/introduction.md)側面的三角形突起即是此處說的“埠”。輸出埠必定位於元件右側，輸入埠必定位於左側。

一個輸入埠只能連線一條導線，輸出埠則沒有導線數量限制。如需將多條導線彙集到單個輸入埠處，應使用[或門](logic/or_gate.md)。

紅石位粒和普通的紅石粉功能類似，即訊號強度可為0到15。當然，強度為0代表導線為OFF，大於等於1均為ON。

### 導線的使用

左鍵點選輸出埠再左鍵點選輸入埠即可建立導線。右鍵點選已建立的導線可將其清除，左鍵點選已建立的導線則可拿起位粒進行調整。

每條導線均只消耗一枚紅石位粒，且只會在導線連線到輸入埠時消耗位粒。