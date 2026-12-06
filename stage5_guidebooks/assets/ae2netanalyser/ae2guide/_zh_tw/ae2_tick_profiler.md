---
navigation:
    parent: ae2:items-blocks-machines/items-blocks-machines-index.md
    icon: ae2netanalyser:tick_analyser
    title: "ME刻速率分析儀"
categories:
- tools
item_ids:
- ae2netanalyser:tick_analyser
---

# 分析 ME 更新速率

<ItemImage id="ae2netanalyser:tick_analyser" scale="4"></ItemImage>

有時，當你擁有龐大的 ME 網路時，遊戲可能會變得卡頓，但很難排查卡頓原因
從網路中獲取源。 現在，你可以使用 ME 刻速率分析儀輕鬆找出導致卡頓的原因。

## 是什麼讓你的遊戲變得卡頓？

一些 AE 裝置會在遊戲刻期間執行工作。 ME 刻速率分析儀可以測量它們完成工作所需的時間（μs/刻） 
它們的工作並在世界中直觀地顯示這些數值，這有助於你找出耗時最長的部分。

**在多人遊戲伺服器中，你需要 OP 許可權才能使用它，以防止濫用。**

![概覽](./pic/tick_rate.png)

顏色代表該方塊的卡頓程度。 顏色越紅，代表越卡頓。

數字代表該方塊的更新速率。 如果 TPS（每秒刻數）低於 20，你的遊戲就會變得卡頓。
換句話說，遊戲更新速率應始終低於 50000 μs/刻。

一般來說，大多數方塊的更新速率應低於 100 μs/刻，否則可能會導致卡頓。

## 自定義顯示

你可以在配置 GUI 中控制不同更新速率的世界內顯示。

![gui](./pic/gui2.png)

綠點表示顯示對應更新速率範圍內的方塊。 點選該點以啟用/禁用
顯示。
