---
navigation:
  title: "讀取器"
  icon: "reader"
  parent: little_big_redstone:logic.md
  position: 11
categories:
  - logic
item_ids:
  - little_big_redstone:reader
---

# 讀取器

<FloatingColumn width="100" align="right">
	### 模擬
	在比較器模式下，讀取器會取對應方塊的比較器輸出值作為輸出。其他情況下，讀取器只會輸出0（OFF）或1（ON）。
</FloatingColumn>

<Recipe id="little_big_redstone:logic/reader" />

讀取器是一種邏輯元件。它不會接收來自電路內部的訊號，而是會根據相鄰容器方塊的填充程度輸出訊號，讀取的方向可配置。

讀取器接受的容器包括物品容器（箱子、木桶、熔爐等）、流體容器（模組提供的流體容器）、能量容器（電池等模組提供的FE容器）。預設情況下，讀取器會讀取物品的填充程度，可在配置選單中修改讀取物件。

讀取器可配置為檢測容器的填充程度是否達到某個閾值，符合條件才輸出ON。該閾值可為常值或百分比。在值的末尾補上%，即視為使用百分比。

下方示例中，讀取器會在箱子至少填充到50%時點亮紅石燈。

<PaddedBox left="5" top="5">
	<Row>
		<Column>
			<PaddedBox top="4">
				<GameScene zoom="2" padding="0">
					<Block id="minecraft:chest" />
					<BlockAnnotation>
						箱子的填充程度不低於50%
					</BlockAnnotation>
					<Block id="red_microchip" x="-1" />
					<Block id="minecraft:redstone_lamp" x="-2" p:lit="true" />
					<IsometricCamera yaw="200" pitch="30" />
				</GameScene>
			</PaddedBox>
		</Column>
	
		<Column>
			<MicrochipScene color="red" padding="0" marginWidth="16">
				<Logic name="reader" x="0" y="0" type="reader" data="{config:{direction:'west'}}" />
				<Logic name="output" x="32" y="0" type="io" data="{config:{direction:'east',input:false,signal_strength:15}}" />
	
				<Wire from="reader" fromPort="0" to="output" toPort="0" powered="1" />
			</MicrochipScene>
		</Column>
	</Row>
	
	<Row>
		<Column>
			<PaddedBox top="4">
				<GameScene zoom="2" padding="0">
					<Block id="minecraft:chest" />
					<BlockAnnotation>
						箱子的填充程度低於50%
					</BlockAnnotation>
					<Block id="red_microchip" x="-1" />
					<Block id="minecraft:redstone_lamp" x="-2" p:lit="false" />
					<IsometricCamera yaw="200" pitch="30" />
				</GameScene>
			</PaddedBox>
		</Column>
	
		<Column>
			<MicrochipScene color="red" padding="0" marginWidth="16">
				<Logic name="reader" x="0" y="0" type="reader" data="{config:{direction:'west'}}" />
				<Logic name="output" x="32" y="0" type="io" data="{config:{direction:'east',input:false,signal_strength:15}}" />
	
				<Wire from="reader" fromPort="0" to="output" toPort="0" />
			</MicrochipScene>
		</Column>
	</Row>
</PaddedBox>