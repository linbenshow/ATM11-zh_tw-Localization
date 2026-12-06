---
navigation:
  parent: aae_intro/aae_intro-index.md
  title: "反應室"
  icon: advanced_ae:reaction_chamber
categories:
  - advanced devices
item_ids:
  - advanced_ae:reaction_chamber
---

# 反應室

<BlockImage id="advanced_ae:reaction_chamber" scale="4"></BlockImage>

反應室能夠利用催化劑流體和大量的
power. 這樣做可以迫使自然發生的反應在處理倉內部進行，大多數情況下
由於受控環境，獲得更高效的結果。

## 為反應室供能

當加速時，反應室可能會非常耗能。 使用加速卡會增加
總能量消耗被消耗，增加了每刻所需的能量。 當直接透過ME系統使用能量時，
反應室將嘗試抽取處理一個 tick 所需的能量，如果失敗，你可能會遇到
閃爍，當系統電力開啟和關閉時。 為了解決此問題，AE 系統需要配備
以以下形式的能量快取器 <ItemLink id="ae2:dense_energy_cell" />. 處理倉也能夠抽取
如果驅動器中有可用的能量單元（來自應用通量），直接從中獲取能量，以為自己充電併合成
而無需消耗 ME 能量快取。 如果沒有足夠的能量，減少加速卡的數量也是一種選擇。
目前有更多的發電設施可用。 為了能夠正常為其供能，有幾種選擇。
* 注意：零件形式的樣板供應器或介面（連線線上纜上）不提供網路連線。 為了能夠
若要使用它們為反應室供能，你還需要將一根福魯伊克斯色線纜直接連線到反應室上。

### 完整方塊樣板供應器

完整的方塊樣板供應器能夠將反應室直接連線到 AE2 網路，允許能量
在需要時提取，並移除反應室內部快取的需求。 如果網路中儲存的總能量
低於每刻所需能量，進度將會減慢，並且螢幕上會顯示警告。
對於此方法，建議將網路連線到幾個 <ItemLink id="ae2:dense_energy_cell" />.

### 外接電源

為反應室供能的另一種方法是使用外接電源。 任何可以推送的來源
能量應足以填滿其快取並開始處理。 如果接收到的能量處於
不足的速率，處理倉的螢幕上會顯示警告。

### 感應卡（需要額外模組：應用通量）

感應卡可以插入線纜部件樣板供應器或定向樣板供應器中，允許它們
export power stored in Energy Cells. As long as it is set up properly, it should fill the energy storage of the Reaction
處理倉，使其能夠工作。 但請注意，感應卡以及某些其他 AE2 元件具有
預熱計時器，起步緩慢並隨時間增加速度。 這意味著合成速度起初不會達到最大值
由於缺乏儲存的能量，但隨著合成的進行，感應卡應該能夠提供足夠的能量。