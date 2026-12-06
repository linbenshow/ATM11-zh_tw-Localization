---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "能量"
  icon: energy_cell
---

# 能量

你的網路需要能量才能執行。 網路有一個能量池， [裝置](../ae2-mechanics/devices.md) 直接從中抽取，並且
<ItemLink id="vibration_chamber" />, <ItemLink id="energy_acceptor" /> （和 <ItemLink id="controller" />) 會增加到。 你可以
透過右鍵點選網路上的任意位置 <ItemLink id="network_tool" /> 或透過
右鍵點選該網路的控制器（如果有的話）。 這種全網路範圍的儲存和分配意味著
沒有能量傳輸速率限制，因此裝置可以抽取任意大量的能量，並且
能源接收器可以以幾乎無限的速度接收能量，僅受限於你的能量儲存。

## 接受能量

<Row>
  <BlockImage id="energy_acceptor" scale="4" />

  <GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/blocks/cable_energy_acceptor.snbt" />
  </GameScene>

  <BlockImage id="controller" p:state="online" scale="4" />

  <BlockImage id="vibration_chamber" p:active="true" scale="4" />
  
  <BlockImage id="crystal_resonance_generator" scale="4" />
</Row>

AE2 內部不使用 Forge Energy（在 Forge 上）或 TechReborn Energy（在 Fabric 上）。 取而代之的是，它將其轉換為
其自帶的單位，AE。 這種轉換是單向的。 能量可以透過 <ItemLink id="energy_acceptor" /> 和
<ItemLink id="controller" />，不過控制器面板更適合用於更多 [通道](../ae2-mechanics/channels.md).
它也可以由 <ItemLink id="vibration_chamber" /> 或被動使用 <ItemLink id="crystal_resonance_generator" />，但 AE2 被設計為
與其他擁有更好能量生成的科技模組配合使用。

所有這些都意味著，在規劃你的基地佈局時，最好將 AE2 網路視為一臺大型多方塊機器
能量分配基礎設施。

Forge能量和Techreborn能量的轉換比例為

*   2 FE = 1 AE (Forge)
*   1 E  = 2 AE (Fabric)

## 能量儲存

<Row>
  <BlockImage id="energy_cell" scale="4" p:fullness="4" />

  <BlockImage id="dense_energy_cell" scale="4" p:fullness="4" />

  <BlockImage id="creative_energy_cell" scale="4" />
</Row>

出於顯而易見的原因，網路在一個遊戲刻內接收或消耗的能量不能超過其儲存上限。 如果一個網路
只能儲存 800 AE，當其 [裝置](../ae2-mechanics/devices.md) 請求能量，它們最多隻能使用800 AE（假設儲存已滿），
並且能源接收器最多隻能向網路注入 800 AE（假設儲存為空）。

這是導致異常行為的常見原因：玩家搭建了一個小型網路，僅包含能源接收器、驅動器、終端和
某些裝置並嘗試將它們物品欄中的大量物品傾倒進網路。 一次插入大量物品 
在該遊戲刻內所需的能量超過了網路中的儲存量，導致部分物品未被插入，
並且網路耗盡能量而因此重啟。

**這可以透過新增能量電池來解決。**

每根線纜、機器或部件都有一個內建的 25 AE 能量緩衝器。

<ItemLink id="controller" /> 擁有少量內部能量儲存，每方塊8k AE。

該 <ItemLink id="energy_cell" /> 可儲存200k AE（相當於25個控制器方塊），對於大多數用例，僅需一個便已足夠，
輕鬆應對正常網路使用時的能量湧流。

該 <ItemLink id="dense_energy_cell" /> 可儲存1.6M AE（相當於8個能量單元），非常適合想依靠儲存能量執行網路的情況，或
處理大型 [空間儲存](spatial-io.md) 裝置。

該 <ItemLink id="creative_energy_cell" /> 是一個用於測試的創造模式物品，可以提供無限的拋瓦！！！或其它東西。
