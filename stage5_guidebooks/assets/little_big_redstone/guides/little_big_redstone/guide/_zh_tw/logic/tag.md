---
navigation:
  title: "標信器"
  icon: "tag"
  parent: little_big_redstone:logic.md
  position: 12
categories:
  - logic
item_ids:
  - little_big_redstone:tag
---

# 標信器

<FloatingColumn width="100" align="right">
	### 模擬
	標信器所輸出訊號的值與輸入訊號的相等。在有多個輸入訊號的情況下（如閾值>1），則使用最高訊號的值用作輸出。
</FloatingColumn>

<Recipe id="little_big_redstone:logic/tag" />

標信器可在電路間無線收發訊號。它有兩個模式：發信和探測。探測端是接受訊號的一端，發信端則是傳送的一端。

<br />

每個標信器都有一個標籤集合。探測端只能探測到同標籤的發信端。標籤對**大小寫敏感**。可以選擇不填寫標籤，留空標籤的探測端只能探測到同樣留空標籤的發信端。

探測端有一個閾值設定，它只會在探測到該數量個發信端後輸出ON。例如，有一個閾值為2、標籤為“something”的探測端；要讓它輸出ON，就必須有至少2個標籤為“something”的發信端為ON。

注意，探測端可以探測到同一個電路中的發信端。

<br />

還可設定探測端是否全域性。也即，它是否會探測多人服務端中其他人放置的發信端。預設情況下，探測端不是全域性的——它們只會探測你自己放置的發信端。

<br />

下方示例中，發信端和探測端的標籤相同。而因為兩者標籤一致，且探測端閾值為1，所以只要發信端為ON，探測端就會輸出ON。

<Row>
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input1" x="0" y="0" type="io" hide={true} />
			<Logic name="output1" x="32" y="0" type="tag" data="{config:{input:false,label:'something'}}" />

			<Logic name="tag2" x="64" y="0" type="tag" data="{config:{label:'something'}}" />
			<Logic name="input2" x="64" y="0" type="io" data="{config:{direction:'south'}}" hide={true} />
			<Logic name="output2" x="96" y="0" type="io" data="{config:{input:false,direction:'east',signal_strength:15}}" hide={true} />

			<Wire from="input1" fromPort="0" to="output1" toPort="0" />
			<Wire from="input2" fromPort="0" to="output2" toPort="0" />

			<RedstoneSignal step="0" direction="north" strength="15" />
			<RedstoneSignal step="0" direction="south" strength="15" />
			<RedstoneSignal step="1" direction="north" strength="0" />
			<RedstoneSignal step="1" direction="south" strength="0" />
		</MicrochipScene>
	</Column>
</Row>

而此處示例中兩標信器的標籤不同。因此探測端無法探測到發信端。

<Row>
	<Column>
		<MicrochipScene color="red" marginWidth="16" includeToolbar={true}>
			<Logic name="input1" x="0" y="0" type="io" hide={true} />
			<Logic name="output1" x="32" y="0" type="tag" data="{config:{input:false,label:'something'}}" />

			<Logic name="input2" x="64" y="0" type="tag" data="{config:{label:'something_else'}}" />
			<Logic name="output2" x="96" y="0" type="io" data="{config:{input:false,direction:'south',signal_strength:15}}" hide={true} />

			<Wire from="input1" fromPort="0" to="output1" toPort="0" />
			<Wire from="input2" fromPort="0" to="output2" toPort="0" />

			<RedstoneSignal step="0" direction="north" strength="15" />
			<RedstoneSignal step="1" direction="north" strength="0" />
		</MicrochipScene>
	</Column>
</Row>