---
navigation:
  title: "電池"
  icon: "battery"
  parent: little_big_redstone:logic.md
  position: 13
categories:
  - logic
item_ids:
  - little_big_redstone:battery
---

# 電池

<FloatingColumn width="100" align="right">
	### 類比訊號
	電池的輸出訊號強度會等於所設定的訊號強度值，且不會超出 0 至 15 的範圍。
</FloatingColumn>

<Row>
	<Column>
		<Recipe id="little_big_redstone:logic/battery" />
	</Column>

	<Column>
		<GameScene zoom="1.48" padding="3" interactive={true}>
			<ImportStructure src="../assets/structures/battery.snbt" />
			<IsometricCamera yaw="150" pitch="30" />
		</GameScene>
	</Column>
</Row>

電池是一個非常簡單的邏輯元件。它的輸出訊號強度將始終等於所設定的訊號強度數值。

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="battery" x="0" y="0" type="battery" />
	<Logic name="output" x="32" y="0" type="io" data="{config:{input:false,signal_strength:15}}" hide={true} />

	<Wire from="battery" fromPort="0" to="output" toPort="0" />
</MicrochipScene>
