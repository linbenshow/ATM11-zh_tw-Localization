---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "空間錨"
  icon: spatial_anchor
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:spatial_anchor
---

# 空間錨

<BlockImage id="spatial_anchor" p:powered="true" scale="8"/>

AE2 網路需要被區塊載入，其任意 [裝置](../ae2-mechanics/devices.md) 才能正常運作，
如果網路只有部分被載入，它可能無法正常執行。
空間錨解決了這個問題。 它會強制載入其網路所佔用的區塊。
單根延伸跨越區塊邊界的線纜就足以載入那個新區塊。

它會將其“載入”傳播到 [量子環](quantum_bridge.md)，但不能跨維度傳播，所以如果你
擁有通往地獄的量子環，你需要在主基地的網路和地獄的網路上各放置一個空間錨。

預設情況下，它還會在其載入的區塊中啟用隨機刻，但這可以在AE2配置檔案中關閉。

它可以用 <ItemLink id="certus_quartz_wrench" />，如果你出於某些原因想要這樣做的話。

## 設定

*   空間錨提供訪問全域性設定的許可權，用於在 AE 或 E/FE 中檢視能量。
*   可以顯示全息投影，展示正在載入的區塊。

## 能量

空間錨將消耗 [能量](../ae2-mechanics/energy.md) 根據此公式計算：

e = 80 + (x\*(x+1))/2

其中 x 是正在載入的區塊數量

## 配方

<RecipeFor id="spatial_anchor" />
