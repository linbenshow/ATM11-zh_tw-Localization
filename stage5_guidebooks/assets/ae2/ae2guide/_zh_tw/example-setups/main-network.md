---
navigation:
  parent: example-setups/example-setups-index.md
  title: "一個示例“主網路”"
  icon: controller
---

# 一個示例“主網路”

許多其他設定都會引用一個“主網路”。 你可能還會問，所有這些 [裝置](../ae2-mechanics/devices.md) 連線
整合成一個功能完善的系統。 這是一個示例：

<GameScene zoom="2.5" interactive={true}>
  <ImportStructure src="../assets/assemblies/small_base_network.snbt" />

    <BoxAnnotation color="#33dd33" min="5 1 10" max="9 7 14" thickness="0.05">
        一大群樣板供應器和組裝機為合成、切石和鍛造樣板提供了充足的空間。
        棋盤格佈局允許樣板供應器在保持緊湊的同時並行使用多臺組裝機。
        每8個一組可以避免頻道路由錯誤。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="13 10 12" max="14 11 14" thickness="0.05">
        你實際上並不需要那麼大的控制器，你在別人的據點裡看到的所有那些巨大的環形和方塊設計
        主要只是為了看起來很酷。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="13 12 13" max="14 13 14" thickness="0.05">
        每個優秀的網路都有一個能量單元，以允許每個遊戲刻有更高的能量輸入，並且 
        平滑電力波動。
    </BoxAnnotation>
    
    <BoxAnnotation color="#33dd33" min="2 1 10" max="4 4 13" thickness="0.05">
        你可能想要使用其他模組的能源，比如反應堆、光伏板、發電機或者
        任何東西。諧振倉還可以，但AE2被設計為在模組包中使用，並使用你的 
        基地的主發電機。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="15 1 9" max="16 3 14" thickness="0.05">
        偽裝塊可用於隱藏牆壁後的東西。
    </BoxAnnotation>
    <BoxAnnotation color="#33dd33" min="15 3 12" max="16 10 14" thickness="0.05">
        偽裝塊可用於隱藏牆壁後的東西。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="13 9 7" max="14 10 9" thickness="0.05">
        你的常規儲存不需要那麼多驅動器倉和元件，2–4 個驅動器的 4k 或 16k 儲存就足夠了
        元件幾乎總是足夠了。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="13 9 10" max="14 11 11" thickness="0.05">
        對於大容量儲存，你需要過濾為特定物品的大型元件，放置在設定為更高
        優先順序。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="10 9 13" max="11.7 13 14" thickness="0.05">
        基於介面的自動補貨。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="6 10 12" max="9 12 15" thickness="0.05">
        將充電器自動化設定擴充套件到多個充電器的邏輯延伸。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="2 10 12" max="5 11 15" thickness="0.05">
        另一種自動化處理器的方法，因為壓印器在1.20版本中現在可以自動輸出產物。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="3 10 10" max="4 12 11" thickness="0.05">
        另一種自動化處理器的方法，因為壓印器在1.20版本中現在可以自動輸出產物。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="7.2 9.2 8.2" max="7.8 10 8.8" thickness="0.05">
        無線訪問點位於中間，因為它的範圍是球形的。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="14 1 2" max="16 5 7" thickness="0.05">
        通常你會擁有 1–2 個大型合成CPU來處理大型合成任務，以及幾個較小的CPU來處理次要的
        任務，而大型合成CPU正忙。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="5 3 6" max="6 4 7" thickness="0.05">
        有時子網可能需要自己的控制器，如果有超過8個裝置（比如分配到超過
        8個位置）。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="7.3 1 3.3" max="9.7 4 6" thickness="0.05">
        賽特斯自動化農場。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="10.3 1 2.3" max="12.7 3.7 5" thickness="0.05">
        投水自動化。
    </BoxAnnotation>

  <IsometricCamera yaw="135" pitch="15" />
</GameScene>
