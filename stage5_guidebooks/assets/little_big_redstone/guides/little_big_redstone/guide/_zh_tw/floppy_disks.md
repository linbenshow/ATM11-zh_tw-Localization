---
navigation:
  title: "軟盤"
  icon: "red_floppy_disk"
  position: 4
item_ids:
  - little_big_redstone:white_floppy_disk
  - little_big_redstone:light_gray_floppy_disk
  - little_big_redstone:gray_floppy_disk
  - little_big_redstone:black_floppy_disk
  - little_big_redstone:brown_floppy_disk
  - little_big_redstone:red_floppy_disk
  - little_big_redstone:orange_floppy_disk
  - little_big_redstone:yellow_floppy_disk
  - little_big_redstone:lime_floppy_disk
  - little_big_redstone:green_floppy_disk
  - little_big_redstone:cyan_floppy_disk
  - little_big_redstone:light_blue_floppy_disk
  - little_big_redstone:blue_floppy_disk
  - little_big_redstone:purple_floppy_disk
  - little_big_redstone:magenta_floppy_disk
  - little_big_redstone:pink_floppy_disk
---

# 軟盤

<FloatingColumn align="right">
	<PaddedBox left="5">
		<Recipe id="little_big_redstone:floppy_disk/red" />
	</PaddedBox>
</FloatingColumn>

<FloatingColumn>
	<PaddedBox left="5" right="10" bottom="0">
		<Row gap="1">
			<ItemImage id="red_floppy_disk" />
			<ItemImage id="orange_floppy_disk" />
			<ItemImage id="yellow_floppy_disk" />
			<ItemImage id="lime_floppy_disk" />
		</Row>
		<Row gap="1">
			<ItemImage id="green_floppy_disk" />
			<ItemImage id="cyan_floppy_disk" />
			<ItemImage id="light_blue_floppy_disk" />
			<ItemImage id="blue_floppy_disk" />
		</Row>
		<Row gap="1">
			<ItemImage id="purple_floppy_disk" />
			<ItemImage id="magenta_floppy_disk" />
			<ItemImage id="pink_floppy_disk" />
			<ItemImage id="brown_floppy_disk" />
		</Row>
		<Row gap="1">
			<ItemImage id="white_floppy_disk" />
			<ItemImage id="light_gray_floppy_disk" />
			<ItemImage id="gray_floppy_disk" />
			<ItemImage id="black_floppy_disk" />
		</Row>
	</PaddedBox>
</FloatingColumn>

軟盤能儲存[微晶片](microchips.md)中的程式，並將其安裝到其他微晶片，操作簡單快捷。

手持軟盤對微晶片按下&zwnj;**<KeyBind id="key.sneak" />**+**<KeyBind id="key.use" />**&zwnj;，即可將微晶片的程式存入軟盤。

軟盤記憶體儲有微晶片程式時，可對微晶片按下&zwnj;**<KeyBind id="key.use" />**&zwnj;為其安裝程式；如此操作需要你持有所需的邏輯元件和紅石位粒。在副手持有軟盤時放置微晶片也會自動進行安裝。在安裝程式時，[邏輯陣列](logic_arrays.md)中的物品視為直接存放於物品欄中。手持軟盤看向微晶片時，快捷欄上方會顯示安裝程式所需的物品。

微晶片程式還可以儲存到本地和從本地讀取！持有軟盤（且未看向微晶片）時按下&zwnj;**<KeyBind id="key.use" />**&zwnj;可開啟相關選單。“儲存”按鈕會將當前程式儲存為檔案，其名稱需在“程式名稱”文字框中指定。與之類似，“載入”按鈕會根據所給名稱從檔案中載入程式。如果沒有檔案使用所給名稱，“載入”按鈕就無法點選。已儲存的程式在遊戲目錄內的&zwnj;**/little_big_redstone/microchips**&zwnj;目錄下。這些檔案可跨世界和伺服器訪問。