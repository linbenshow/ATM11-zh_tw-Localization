---
navigation:
  title: "技巧與竅門"
  position: 20
---

# 技巧與竅門

一堆隨機的零碎建議

* 移除 Optifine
* 你可以旋轉並拉近鏡頭到帶有縮放和註釋隱藏/顯示按鈕的手冊場景中
* 保持你的網路呈樹狀結構並避免迴路
* 完整方塊 [裝置](ae2-mechanics/devices.md) 每組 8 個或更少，除非你非常瞭解 [通道](ae2-mechanics/channels.md)
  透過網路路由
* 選擇一種木材並在所有的 [樣板](items-blocks-machines/patterns.md). 是的，啟用替換
  在樣板中有時可行，但在各處使用相同的木材種類能極大減少麻煩。
* 排列你的 [樣板](items-blocks-machines/patterns.md) 在 <ItemLink id="pattern_access_terminal" />/
  將你的模式分佈在你的 [供應器](items-blocks-machines/pattern_provider.md) 以便配方可以並行執行。
* 新增一個 [能量單元](items-blocks-machines/energy_cells.md) 以便你的網路能夠處理能量峰值
* 你可以在 <ItemLink id="condenser" />
* 保持網路整潔的最佳方法是不要放入隨機的怪物掉落物，比如劍和盔甲。 每種獨特的組合
  魔咒和耐久度是另一個 [型別](ae2-mechanics/bytes-and-types.md).
* 當返回合成結果時，必須觸發一個“物品進入系統”事件 [處理樣板](items-blocks-machines/patterns.md),
  例如透過 <ItemLink id="import_bus" />, <ItemLink id="interface" />，或 <ItemLink id="pattern_provider" /> 返回欄位，
  你不能直接將結果透過管道輸送到一個帶有 <ItemLink id="storage_bus" /> 在上面
* 別忘了可以旋轉並拉近鏡頭到帶有縮放和註釋隱藏/顯示按鈕的手冊場景中
* 該 <ItemLink id="pattern_provider" /> 只會推送完整的配方批次，且僅透過單一側面 這很有用
  用於確保機器不會獲得不完整的批次，但有時你希望原料去往多個地方。
  你可以使用一個 <ItemLink id="interface" />，作為 [“管道”子網](example-setups/pipe-subnet.md) 或使用
  它容納多種不同物品堆、流體、化學品等的能力。 一次性全部處理，將其用作一種中間容器/儲罐
* 你可以旋轉並拉近鏡頭到帶有縮放和註釋隱藏/顯示按鈕的手冊場景中