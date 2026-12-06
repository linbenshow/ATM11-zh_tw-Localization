---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "P2P通道"
  icon: me_p2p_tunnel
  position: 210
categories:
- devices
item_ids:
- ae2:me_p2p_tunnel
- ae2:redstone_p2p_tunnel
- ae2:item_p2p_tunnel
- ae2:fluid_p2p_tunnel
- ae2:fe_p2p_tunnel
- ae2:light_p2p_tunnel
---

# 點對點通道

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_tunnels.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

P2P 通道是一種移動物品、流體、紅石訊號、能量、光和 [通道](../ae2-mechanics/channels.md)
繞過網路移動，而不與網路直接互動。 P2P通道有許多變體，但每個
只傳輸其特定型別的事物。 它們本質上就像直接連線的傳送門
遠處的兩個方塊面。 它們不是雙向的，而是有明確的輸入和輸出。

![傳送門](../assets/assemblies/p2p_portal.png)

例如，面向物品 P2P 的漏斗將表現得像它直接連線到木桶一樣，物品將會流動。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_hopper_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

然而，兩個相鄰的木桶之間不會互相傳輸物品。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_barrel_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

還有其他變體，如紅石 P2P。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_redstone.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

以及用於傳輸頻道的 ME P2P 通道。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_channels.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## P2P通道型別與共鳴

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_tunnels.snbt" />
  <IsometricCamera yaw="180" pitch="90" />
</GameScene>

P2P通道有許多種型別。 只有 ME P2P 通道可以直接合成，其他的都是透過右鍵點選其他
帶有特定物品的 P2P 通道：
- ME P2P通道是使用任意 [管道](../items-blocks-machines/cables.md).
- 紅石P2P通道是使用各種紅石構件右鍵選中的。
- 物品 P2P 通道透過使用箱子或漏斗右鍵點選來選擇
- 流體P2P通道是使用桶或瓶子右鍵選中的。
- 能源P2P通道是使用幾乎任何含能物品右鍵選中的。
- 光 P2P 通道透過使用火把或螢光石右鍵點選來選擇

某些通道型別有一些特殊之處。 例如，ME P2P通道的通道無法穿過其他ME P2P通道，並且
能源P2P通道透過增加其
[能量](../ae2-mechanics/energy.md) draw.

## 最常用的 P2P 形式

P2P通道最常見的用例是使用ME P2P通道來壓縮 [頻道](../ae2-mechanics/channels.md) 傳輸。
無需使用成束的緻密線纜，單根緻密線纜即可用於傳輸大量通道。

在這個示例中，8個 ME P2P 輸入端從主網路獲取 256 個通道（8*32） <ItemLink id="controller" /> 和 8 個 ME P2P 輸出端 
將它們輸出到別處。 請注意每個P2P通道輸入或輸出各佔用1個通道。 因此我們可以傳輸許多通道 
透過細線纜。 由於我們的P2P通道位於專用的 [子網路](../ae2-mechanics/subnetworks.md)，我們並沒有
甚至為此佔用主網路的任何頻道！ 此外請注意，雖然P2P通道可以直接放置
對著控制器，一根 [ME緻密線纜](../items-blocks-machines/cables.md#smart-cable) 可以放置在中間，以便更直觀地檢視通道。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/p2p_compact_channels.snbt" />

  <BoxAnnotation color="#dddddd" min="1.3 1.3 6.3" max="2 2.7 6.7">
        石英纖維在主網路和P2P子網路之間共享能量。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4.1 0 5.7" max="5 2.3 6.4">
        你可以將隧道輸入直接放置在控制器上，或者將電纜連線到它。
  </BoxAnnotation>

  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

再舉一個例子（包括其與 [量子環](quantum_bridge.md)) 請看這張我懶得畫的畫圖示意圖
潤色

![P2P通道和量子環](../assets/diagrams/p2p_quantum_network.png)

## 巢狀

然而，你不能利用它透過單根線纜傳輸無限數量的通道。 ME P2P 通道的頻道將不會
穿過另一個ME P2P通道，因此你不能遞迴巢狀它們。 觀察ME P2P通道的外層
紅色線纜上的都已離線。 請注意這僅適用於ME P2P通道，其他型別的P2P通道可以穿過ME P2P通道，
正如紅石 P2P 通道正常工作所見。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_nesting.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

## 連結

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_linking_frequency.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

P2P通道連線的末端可以使用 <ItemLink id="memory_card" />. 頻率將會顯示
作為通道背面的一組2x2顏色陣列。
- 按住 Shift 右鍵點選以生成新的 P2P 連結頻率。
- 右鍵點選以貼上設定、升級卡或連結頻率。

你按住 Shift 右鍵點選的通道將是輸入端，而你右鍵點選的通道將是輸出端。 你可以擁有多個輸出，
但對於ME P2P通道，輸入端流動的通道會在輸出端之間分配，因此你無法複製通道。

## 配方

<RecipeFor id="me_p2p_tunnel" />