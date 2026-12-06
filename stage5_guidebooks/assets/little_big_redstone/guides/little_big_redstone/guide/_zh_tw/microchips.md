---
navigation:
  title: "微晶片"
  icon: "red_microchip"
  position: 1
item_ids:
  - little_big_redstone:white_microchip
  - little_big_redstone:light_gray_microchip
  - little_big_redstone:gray_microchip
  - little_big_redstone:black_microchip
  - little_big_redstone:brown_microchip
  - little_big_redstone:red_microchip
  - little_big_redstone:orange_microchip
  - little_big_redstone:yellow_microchip
  - little_big_redstone:lime_microchip
  - little_big_redstone:green_microchip
  - little_big_redstone:cyan_microchip
  - little_big_redstone:light_blue_microchip
  - little_big_redstone:blue_microchip
  - little_big_redstone:purple_microchip
  - little_big_redstone:magenta_microchip
  - little_big_redstone:pink_microchip
---

# 微晶片

<FloatingColumn align="right">
	<PaddedBox left="5">
		<Recipe id="little_big_redstone:microchip/red" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<PaddedBox left="5" right="10" bottom="5">
		<GameScene zoom="1.5" padding="0" background="transparent">
			<ImportStructure src="assets/structures/microchips.snbt" />
			<IsometricCamera yaw="135" pitch="30" />
		</GameScene>
	</PaddedBox>
</FloatingColumn>

微晶片是一類紅石方塊，可在其中放置[邏輯元件](logic/introduction.md)以搭建複雜的系統。邏輯元件之間可用[導線](redstone_bits.md)相連，以在元件之間傳遞訊號。

微晶片的選單可以滾動滾輪縮放。按住左鍵拖動可移動電路編輯介面的視野。

### 方向

使用對世界輸入輸出的邏輯元件時，應當設定該元件使用的互動面方向。微晶片支援軸向方向，也即<Color color="#4CFF00">北</Color>、<Color color="#0094FF">南</Color>、<Color color="#FF0000">東</Color>、<Color color="#FF6A00">西</Color>、<Color color="#FFFFFF">上</Color>、<Color color="#FFD800">下</Color>。按住&zwnj;**<KeyBind id="key.sneak" />**&zwnj;看向微晶片的側面可檢視該面對應方向的顏色。

### 染色

微晶片可以染成標準的16種染料顏色，其選單也會使用該顏色。邏輯元件可以獨立於微晶片進行染色，但預設情況下它們會繼承所處微晶片的顏色。可以和往常一樣在合成方格內為邏輯元件染色，也可選擇用染料右鍵點選選單中的邏輯元件。

可以使用水桶和雪球去除邏輯元件的染色效果，操作方法類似。雪球使用後即消耗，而水桶不會消耗。