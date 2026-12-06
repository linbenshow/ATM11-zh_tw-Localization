---
navigation:
  parent: example-setups/example-setups-index.md
  title: "自動調節造石機"
  icon: minecraft:cobblestone
---

# 自動調節造石機

鵝卵石發電機的自動化很簡單，只需讓 <ItemLink id="annihilation_plane" /> 為一個標準的原版
手動造石機。 然而，這樣做最終會導致你的網路被鵝卵石填滿，因此需要一些調節
是期望的。

由於破壞面板的工作方式（它們的行為類似於 <ItemLink id="import_bus" />)，我們不能簡單地放置一個 <ItemLink id="level_emitter" />
面朝 <ItemLink id="export_bus" /> 帶有 <ItemLink id="redstone_card" /> （因為你不能直接從輸入匯入到輸出
且中間沒有儲存元件）。 我們需要採取一些更迂迴的方法。

<ItemLink id="toggle_bus" /> 允許你使用紅石訊號連線和斷開網路的一部分，但它們會導致
網路在它們這樣做時重啟。 有一個簡單的變通方法：將切換匯流排放置在 [子網路](../ae2-mechanics/subnetworks.md)
使其僅重啟子網路。

我們可以擁有一個獨立的 <ItemLink id="annihilation_plane" /> 和 <ItemLink id="storage_bus" /> [子網路](../ae2-mechanics/subnetworks.md)
推入一個 <ItemLink id="interface" /> 在主網路上。 切換匯流排將連線和斷開子網路與
<ItemLink id="quartz_fiber" />，切斷平面裝置的電源。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/regulated_cobble_gen.snbt" />

<BoxAnnotation color="#dddddd" min="3 2 2" max="7 2.3 3">
        （1）破壞面板：沒有配置介面，但可以被附魔效率和耐久以減少能量消耗。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 2" max="2.3 3 3">
        （2）儲存匯流排：在其預設配置介面中。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 2.3 2" max="2.7 2.7 2.3">
        （3）切換匯流排：切換匯流排必須放置在
        子網路，而不是主網路。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 2.3" max="2.7 3.3 2.7">
        (4) 儲存狀態發信器：配置為鵝卵石和所需數量，並設定為“當訊號低於電平時觸發”。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 3" max="2 3 2">
        （5）介面：在其預設配置介面中。
  </BoxAnnotation>

<DiamondAnnotation pos="0 2.5 1.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

<DiamondAnnotation pos="5 1.5 3.5" color="#00ff00">
        含水樓梯可以阻擋水的流動，防止熔岩變成黑曜石。
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="annihilation_plane" /> （1）沒有配置介面，但可以被附魔效率和耐久以減少能量消耗。
* 該 <ItemLink id="storage_bus" /> （2）處於其預設配置介面中。
* 該 <ItemLink id="toggle_bus" /> (3) 必須位於石英纖維的子網路端，而不是主網路，否則主網路
  網路每次切換時都會重啟。
* 該 <ItemLink id="level_emitter" /> （4）已配置所需的物品和數量，並設定為“當水平低於限制時發信”。
* 該 <ItemLink id="interface" /> （5）處於其預設配置介面中。

## 工作原理

1. 造石機制造了一些鵝卵石。
2. 該 <ItemLink id="annihilation_plane" /> 破壞鵝卵石。 
3. 該 <ItemLink id="storage_bus" /> 將鵝卵石儲存在 <ItemLink id="interface" />，將其傳送到主網路。
4. 當主網路中的鵝卵石數量超過設定值時， <ItemLink id="level_emitter" /> 停止
   傳送訊號，關閉 <ItemLink id="toggle_bus" />.
5. 這會切斷子網路的電源，阻止破壞面板工作。
