---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "子網路"
---

# 子網路

<GameScene zoom="4" interactive={true}>
<ImportStructure src="../assets/assemblies/subnet_demonstration.snbt" />

<DiamondAnnotation pos="6.5 2.5 0.5" color="#00ff00">
        物品管道子網
    </DiamondAnnotation>

<DiamondAnnotation pos="5.5 2.5 0.5" color="#00ff00">
        流體管道子網
    </DiamondAnnotation>

<DiamondAnnotation pos="4.5 2.5 0.5" color="#00ff00">
        過濾破壞面板
    </DiamondAnnotation>

<DiamondAnnotation pos="3.5 2.5 0.5" color="#00ff00">
        成型面板子網
    </DiamondAnnotation>

<DiamondAnnotation pos="2.5 2.5 0.5" color="#00ff00">
        子網利用介面-儲存匯流排的互動機制充當本地子儲存，讓主
網路可以訪問
    </DiamondAnnotation>

<DiamondAnnotation pos="1.5 1.5 0.5" color="#00ff00">
        另一個物品管道子網，用於將充能物品返回到樣板供應器
    </DiamondAnnotation>

<IsometricCamera yaw="195" pitch="30" />
</GameScene>

“子網路”是一個定義相當寬泛的術語，但人們可以說，子網路是任何 [網路](../ae2-mechanics/me-network-connections.md) 支援你的
主網路或執行一些小任務。 它們通常足夠小，不需要控制器。 它們主要有 2 種用途：

* 限制 [裝置](../ae2-mechanics/devices.md) 可以訪問哪些儲存（你不希望“管道”子網上的匯入匯流排訪問你的主網路
    儲存，否則它會將物品放入你的儲存單元中，而不是放入目標容器）。
* 為了節省主網路上的通道，比如讓樣板供應器輸出到連線了多個儲存
    將資料匯流排連線到多臺機器上，只佔用1個頻道，而不是在每臺機器上都放置一個樣板供應器，佔用多個頻道。

在構建子網路時，非常重要的一點是追蹤 [網路連線](../ae2-mechanics/me-network-connections.md).
通常，人們會隨意堆放一些介面、匯流排之類的裝置，並期望它成為一個子網路，而
所有裝置仍然透過各種塗整個方塊的裝置連線到主網路。

不同顏色的線纜與建立子網無關，只是它們不會互相連線。

一些子網路示例如下：

* 用一個能夠決定如何最好地利用你垃圾的整個AE2網路來取代你的垃圾桶或虛空升級的裝置。 智慧地
  根據可用性和需求，將物品路由到一組堆肥器或某些模組的回收機。
* 構建抽象。 從子網路管理複雜合成任務的所有細節，所以從
  從主網路的角度來看，整個工廠“看起來”就像一臺機器。
* 並行化。 用10臺慢速機器替換一臺慢速機器。 從主網路的角度來看，
  沒有任何變化，你甚至沒有使用更多的通道。
* 一個匯入匯流排和儲存匯流排，用於將物品或流體從一個容器傳輸到另一個容器，就像物品管道或流體管道一樣。
* 一個破壞面板和儲存匯流排，使得破壞面板只能將其破壞的物品放入儲存匯流排，從而允許你對破壞面板進行過濾。
* 一個介面和成型面板，使得任何插入介面的物品都會被推送到成型面板，並被放置/掉落到世界中。
* 一個自動合成賽特斯石英的裝置，由 <ItemLink id="level_emitter" /> 在主網路上。
* 一個專用的儲存系統，可透過介面上放置儲存匯流排的特殊互動從主網路訪問，以便儲存農場的產出，而不會無限溢位你的主儲存。
* 等等

對於建立子網非常有用的是 <ItemLink id="quartz_fiber" />. 它在網路之間傳輸能量，而無需
連線它們，讓你無需到處放置能源接收器和能量線纜就能為子網供電。
