---
navigation:
  title: "I/O埠"
  icon: "io"
  parent: little_big_redstone:logic.md
  position: 10
categories:
  - logic
item_ids:
  - little_big_redstone:io
---

# I/O埠

<FloatingColumn width="100" align="right">
	### 模擬
	I/O埠所輸出訊號的值與輸入訊號的相等。
</FloatingColumn>

<Recipe id="little_big_redstone:logic/io" />

I/O埠是對電路傳入和從電路讀取紅石訊號的途徑。將I/O埠放入電路後，微晶片的對應面即會變為紅石面，可藉此輸入輸出紅石訊號。

<br />

每個I/O埠都有一個對應方向：<Color color="#4CFF00">北</Color>、<Color color="#0094FF">南</Color>、<Color color="#FF0000">東</Color>、<Color color="#FF6A00">西</Color>、<Color color="#FFFFFF">上</Color>、<Color color="#FFD800">下</Color>。潛行看向微晶片可檢視側面對應方向的顏色。

**注意：**&zwnj;單個方向可以是輸入，也可以是輸出，但不能兼做輸入和輸出。如果電路中I/O埠的排布使得某一面同時是輸入和輸出，那麼與之相關的埠均不會運作，且會顯示一則警告。

<br />

I/O埠的訊號強度也可進行配置。埠處於輸入模式時，如要讓其輸出ON，應使輸入紅石訊號的強度大於等於設定值。處於輸出模式時，向埠提供ON訊號，輸出紅石訊號的強度即是所設值。

<Row>
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input" x="0" y="0" type="io" />
			<Logic name="output" x="32" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

			<Wire from="input" fromPort="0" to="output" toPort="0" />
		</MicrochipScene>
	</Column>
	
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input" x="0" y="0" type="io" hide={true} />
			<Logic name="output" x="32" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" />
		
			<Wire from="input" fromPort="0" to="output" toPort="0" />
		</MicrochipScene>
	</Column>
</Row>