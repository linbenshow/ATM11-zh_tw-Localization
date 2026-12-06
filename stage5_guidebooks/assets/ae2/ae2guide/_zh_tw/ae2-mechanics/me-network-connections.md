---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "網路連線"
  icon: fluix_glass_cable
---

# 網路連線

## “網路”是什麼意思？

“網路”是一組 [裝置](../ae2-mechanics/devices.md) 透過能夠傳遞 [通道](../ae2-mechanics/channels.md),
像 [線纜](../items-blocks-machines/cables.md) 或全方塊機器和 [裝置](../ae2-mechanics/devices.md). 
(<ItemLink id="charger" />, <ItemLink id="interface" />, <ItemLink id="drive" />，等等）
從技術上講，實際上單根線纜也是一個網路。

## 關於裝置位置的說明

對於 [裝置](../ae2-mechanics/devices.md) 它們具有特定的網路功能（例如 <ItemLink id="interface" />
向網路儲存推送和從中拉取 [網路儲存](../ae2-mechanics/import-export-storage.md)，一個 <ItemLink id="level_emitter" />
讀取網路儲存內容時，一個 <ItemLink id="drive" /> 作為網路儲存，等等）
裝置的物理位置並不重要。

再次強調， **裝置的物理位置並不重要**. 只要裝置連線到網路即可
（當然還有它連線到了哪個網路）。

## 網路連線

判斷網路中哪些部分已連線的簡便方法是使用 <ItemLink id="network_tool" />. 它會顯示所有
網路中的元件，因此如果你看到了不該看到的內容，或沒看到本應看到的內容，那就說明存在問題。

例如，這是 2 個獨立的網路。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/2_networks_1.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="1 2 2">
        網路 1
  </BoxAnnotation>

<BoxAnnotation color="#5CA7CD" min="2 0 0" max="3 2 2">
        網路 2
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

這也是2個獨立的網路，因為 <ItemLink id="quartz_fiber" /> 共享 [能量](../ae2-mechanics/energy.md)
而不提供網路連線。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/2_networks_2.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="1 2 2">
        網路 1
  </BoxAnnotation>

  <BoxAnnotation color="#5CA7CD" min="1.3 0 0" max="3 2 2">
        網路 2
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

然而，這只是 1 個網路，而不是 2 個獨立的網路。 該 [量子橋](../items-blocks-machines/quantum_bridge.md) 的作用類似於
一個無線 [緻密線纜](../items-blocks-machines/cables.md#dense-cable)，因此兩端位於同一個網路上。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/actually_1_network.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="7 3 3">
        全部屬於 1 個網路
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

這也只是 1 個網路，因為 [管道](../items-blocks-machines/cables.md) 顏色與網路連線無關，唯一的例外是不同顏色的線纜不會
互相連線。 所有顏色的線纜都會連線到福魯伊克斯（或“無色”）線纜。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/actually_1_network_2.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="4 2 2">
        全部屬於 1 個網路
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 子網上下文中的連線

[子網路](../ae2-mechanics/subnetworks.md) 利用網路連線（並且特別 **NOT** 連線）
限制 [裝置](../ae2-mechanics/devices.md) 訪問其他裝置的許可權。

其實，子網就是一個獨立的網路。

例如，拿 [自動礦石預測機](../example-setups/ore-fortuner.md). 這裡有 3 個獨立的網路，
它們都在該設定中服務於特定目的。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/ore_fortuner.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 2" max="3 1 3">
        網路1：充當管道子網。限制匯入匯流排可訪問的內容，從而透過
        成型面板。
  </BoxAnnotation>

  <BoxAnnotation color="#5CA7CD" min="0 0 0" max="3 1 1">
        網路2：充當另一個管道子網。限制破壞面板可訪問的內容，以便它們儲存
        將開採出的礦石區塊存入桶中，而不是放入你的主網路。這也意味著它們不會佔用
        主網路。
  </BoxAnnotation>

  <BoxAnnotation color="#82CD5C" min="2 0 1" max="4 1 2">
        網路3：承載你所有儲存和合成的主網路。實際上只是在這裡提供能量，特別是
        *不* 連線到這 2 個子網。
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## P2P 上下文中的連線

其中一種 [P2P通道](../items-blocks-machines/p2p_tunnels.md) 傳輸 [頻道](channels.md) 而不是物品或流體
或紅石訊號，但這不知為何讓一些人感到困惑。 通道所安裝的網路與
通道所承載的網路。 它們 *會* 可以是同一個網路，但不一定非得是，而且通常也不是。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_channels_network_connection.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="1.98 2 1">
        網路1：被攜帶的網路（通常是你的主網路）
  </BoxAnnotation>

  <BoxAnnotation color="#5CA7CD" min="2.02 0 0" max="3.98 1 1">
        網路2：執行ME P2P通道的網路（通常是 *不* 你的主網路）
  </BoxAnnotation>

  <BoxAnnotation color="#915dcd" min="4.02 0 0" max="6 1 1">
        網路1：被攜帶的網路（通常是你的主網路）
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 不太直觀的連線

在這種情況下，這只是1個網路，因為 <ItemLink id="pattern_provider" />作為全方塊裝置，其行為類似於
一根線纜，以及 <ItemLink id="inscriber" /> 也有類似行為。 因此，網路連線會穿過
供應器和壓印機。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/pattern_provider_network_connection_1.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="4 2 2">
        全部屬於 1 個網路
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

為防止這種情況（這對於許多涉及 [子網](../ae2-mechanics/subnetworks.md)),
你可以用右鍵點選供應器 <ItemLink id="certus_quartz_wrench" /> 使其變為定向，此時它會
不會從一側傳遞通道。

<Row gap="40">
<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/pattern_provider_network_connection_2.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="1.98 2 2">
        網路 1
  </BoxAnnotation>

  <BoxAnnotation color="#5CA7CD" min="2.02 0 0" max="4 2 2">
        網路 2
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/pattern_provider_directional_connection.snbt" />

  <BoxAnnotation color="#ee3333" min="1 .3 .3" max="1.3 .7 .7">
        觀察線纜是如何不連線
  </BoxAnnotation>

  <IsometricCamera yaw="255" pitch="30" />
</GameScene>
</Row>

其他不提供定向網路連線的部件大多是 [子元件](../ae2-mechanics/cable-subparts.md)
[裝置](../ae2-mechanics/devices.md) 像 <ItemLink id="import_bus" />, <ItemLink id="storage_bus" />，以及
<ItemLink id="cable_interface" />.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/subpart_no_connection.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>