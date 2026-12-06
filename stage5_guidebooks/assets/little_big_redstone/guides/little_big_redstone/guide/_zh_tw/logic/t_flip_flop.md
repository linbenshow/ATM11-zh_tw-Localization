---
navigation:
  title: "T觸發器"
  icon: "t_flip_flop"
  parent: little_big_redstone:logic.md
  position: 25
categories:
  - logic
item_ids:
  - little_big_redstone:t_flip_flop
---

# T觸發器

<FloatingColumn width="100" align="right">
	### 模擬
	T觸發器會取將其設為ON的輸入訊號的值用作輸出。
</FloatingColumn>

<Row>
	<Column>
		<Recipe id="little_big_redstone:logic/t_flip_flop" />
	</Column>

	<Column>
		<GameScene zoom="1.48" padding="3" interactive={true}>
			<ImportStructure src="../assets/structures/t_flip_flop.snbt" />
			<IsometricCamera yaw="150" pitch="30" />
		</GameScene>
	</Column>
</Row>

T觸發器是一種邏輯元件，會在接收到ON訊號後翻轉輸出狀態。

<MicrochipScene color="red" includeToolbar={true}>
	<Logic name="1" x="0" y="0" type="io" hide={true} />
	<Logic name="2" x="32" y="0" type="t_flip_flop" />
	<Logic name="3" x="64" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

	<Wire from="1" fromPort="0" to="2" toPort="0" />
	<Wire from="2" fromPort="0" to="3" toPort="0" />

	<RedstoneSignal step="0" direction="north" strength="15" />
	<RedstoneSignal step="1" direction="north" strength="0" />
</MicrochipScene>