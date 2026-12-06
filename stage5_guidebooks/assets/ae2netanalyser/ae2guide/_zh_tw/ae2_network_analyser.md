---
navigation:
    parent: ae2:items-blocks-machines/items-blocks-machines-index.md
    icon: ae2netanalyser:network_analyser
    title: "ME網路分析儀"
categories:
- tools
item_ids:
- ae2netanalyser:network_analyser
---

# 分析ME網路

<ItemImage id="ae2netanalyser:network_analyser" scale="4"></ItemImage>

你是否曾為找出ME網路中哪個裝置離線而苦惱？ 或者只是想看看你的網路
工作時不會顯示頻道編號？ 這是ME網路分析儀！

## 我的ME網路裡發生了什麼？

點選連線到ME網路的任何方塊、線纜或裝置，你將看到每個裝置的狀態以及它們的連線方式 
相互連線。

![概覽](./pic/showoff.png)

不同的顏色和形狀代表不同的狀態。
- 藍色方塊：正常的ME裝置，它們有足夠的通道並且可以透過8個通道。
- 黃色方塊：緻密的ME裝置，它們有足夠的通道並且可以透過32個通道。
- 紅色方塊：離線的ME裝置，它們沒有足夠的通道。
- 藍色連線：此連線最多可容納8個通道。
- 黃色連線：此連線最多可容納32個通道。
- 粉色連線：這是一個ME P2P通道。
- 數字：此連線承載的通道數量。

請注意，最大通道數實際上取決於你的ME通道模式。 分析器在 
無限通道模式已開啟。

## 自定義顯示

你可以在配置GUI中更改分析模式和顏色。

![gui](./pic/gui.png)

ME網路分析儀有5種模式。
- 全部：顯示所有網路狀態。
- 節點：僅顯示節點狀態。
- 連結：僅顯示連結狀態。
- 無數字：不顯示通道數字。
- P2P：僅顯示ME P2P通道。

你也可以更改節點或連線的顏色。

![gui2](./pic/color.png)

