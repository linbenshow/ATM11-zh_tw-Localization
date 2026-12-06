---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "頻道"
  icon: controller
---

# 頻道

應用能源2的 [ME網路](me-network-connections.md) 需要
用於支援 [裝置](../ae2-mechanics/devices.md) 使用網路儲存，或其他網路
服務。 可以把通道想象成連線所有裝置的USB線纜。 一臺計算機只有這麼多的USB埠，只能支援
連線瞭如此多的裝置。 大多數機器、完整方塊裝置和標準線纜只能穿過
up to 8 channels. 你可以將整方塊的裝置和標準線纜想象成一束由 8 根“頻道導線”組成的線纜。 然而， [緻密線纜](../items-blocks-machines/cables.md#dense-cable) 最多支援
to 32 channels. 唯一其他能夠傳輸32的裝置是 <ItemLink id="me_p2p_tunnel" />
以及 [量子環](../items-blocks-machines/quantum_bridge.md). 每當一個裝置佔用一個頻道時，可以想象是從
收納袋，這顯然意味著“導線”在後續線路中不可用。

<GameScene zoom="7" interactive={true}>
  <ImportStructure src="../assets/assemblies/channel_demonstration_1.snbt" />

  <LineAnnotation color="#33ff33" from="1 .4 .7" to="2.4 .4 .7" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .6 .7" to="2.4 .6 .7" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .4 .6" to="2.6 .4 .6" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .6 .6" to="2.6 .6 .6" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .6 .6" to="2.6 .6 .6" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="2.4 .6 .7" to="2.4 .6 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.4 .4 .7" to="2.4 .4 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.6 .6 .6" to="2.6 .6 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.6 .4 .6" to="2.6 .4 1.5" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="2.1 .6 1.5" to="2.4 .6 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.6 .4 1.5" to="2.9 .4 1.5" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="2.6 .6 1.5" to="2.6 .9 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.4 .1 1.5" to="2.4 .4 1.5" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="1 .6 .4" to="3.5 .6 .4" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .4 .4" to="3.5 .4 .4" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="3.5 .6 .4" to="3.5 .9 .4" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="3.5 .1 .4" to="3.5 .4 .4" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="1 .6 .3" to="1.5 .6 .3" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .4 .3" to="1.5 .4 .3" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="1.5 .6 .3" to="1.5 .9 .3" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1.5 .1 .3" to="1.5 .4 .3" alwaysOnTop={true}/>

  <LineAnnotation color="#ff3333" from="3.5 .5 .5" to="5.5 .5 .5" alwaysOnTop={true}>
  線纜中的所有8個通道都已被使用，因此驅動器未獲得通道。  
  </LineAnnotation>

  <LineAnnotation color="#993333" from="1 .5 .5" to="1.25 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="1.5 .5 .5" to="1.75 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="2 .5 .5" to="2.25 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="2.5 .5 .5" to="2.75 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="3 .5 .5" to="3.25 .5 .5" alwaysOnTop={true}/>

  <DiamondAnnotation pos="3.6 0.5 0.5" color="#ff0000">
        線纜中的所有8個通道都已被使用，因此驅動器未獲得通道。
    </DiamondAnnotation>

  <IsometricCamera yaw="15" pitch="30" />
</GameScene>

檢視頻道在網路中的使用情況和路由的一種簡單方法是使用 [智慧線纜](../items-blocks-machines/cables.md)，它將在其上顯示通道的路徑和使用情況。

通道每經過一個節點將消耗 1⁄128 AE/t。 這意味著透過
新增一個 <ItemLink id="controller" /> 供
擁有8個裝置和超過96個節點的網路，你的能量消耗實際上可能會
降低，因為這會改變通道的分配方式。

值得注意的是， **通道與線纜顏色無關**. 線纜顏色的唯一作用是防止線纜相互連線。

## 頻道路由

當使用 <ItemLink id="controller" />,
頻道透過3個步驟進行路由。 它們首先透過相鄰機器尋找到達最近的 [普通線纜](../items-blocks-machines/cables.md)
（玻璃、覆蓋或智慧）。 然後透過該普通線纜尋找到達最近的 [緻密線纜](../items-blocks-machines/cables.md)
（緻密或緻密智慧）。 然後它們透過該緻密線纜走最短路徑到達 <ItemLink id="controller" />.
如果最短路徑已達到上限，一些 [裝置](devices.md) 可能無法獲得所需的頻道，請使用
利用染色線纜、線纜錨和通道來確保通道按你期望的路徑傳輸。

例如，在這種情況下某些驅動器無法獲得通道，因為儘管線纜中有足夠的容量，
通道會嘗試走最短路徑，這會導致某些線纜過載而其他線纜空閒。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/channel_path_length_issue.snbt" />

  <LineAnnotation color="#33ff33" from="3 .5 1.4" to="0.4 0.5 1.4" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 .5 1.4" to="0.4 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 0.5 3.6" to="1.4 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1.4 0.5 3.6" to="1.4 0.5 5" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#33ff33" from="3 0.5 3.6" to="1.6 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1.6 0.5 3.6" to="1.6 0.5 5" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#ff3333" from="3 .5 1.6" to="0.6 .5 1.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#ff3333" from="0.6 .5 1.6" to="0.6 .5 3.4" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#ff3333" from="0.6 .5 3.4" to="1.4 .5 3.4" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#ff3333" from="3 .5 3.4" to="1.6 .5 3.4" alwaysOnTop={true} thickness="0.05"/>

  <BoxAnnotation color="#dddddd" min="1.2 0.2 3.2" max="1.8 0.8 3.8" alwaysOnTop={true} thickness="0.05">
        超過8個頻道嘗試從此處路由，因此部分被切斷。
  </BoxAnnotation>

  <IsometricCamera yaw="90" pitch="90" />

</GameScene>

可以透過更仔細地限制頻道可經過的路徑來解決這個問題。 網路應呈樹狀（或灌木狀）。
應儘量減少迴路和不確定的頻道路徑。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/channel_path_length_issue_fix.snbt" />

  <LineAnnotation color="#33ff33" from="3 .5 1.4" to="0.4 0.5 1.4" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 .5 1.4" to="0.4 0.5 5.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 0.5 5.6" to="1 0.5 5.6" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#33ff33" from="3 0.5 3.6" to="1.6 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1.6 0.5 3.6" to="1.6 0.5 5" alwaysOnTop={true} thickness="0.05"/>

  <IsometricCamera yaw="90" pitch="90" />

</GameScene>

## 自組網路

沒有 <ItemLink id="controller" />
被視為臨時的，最多可以支援8個使用通道的裝置。
一旦超過8個裝置，網路中使用通道的裝置將會關閉。
你可以移除裝置或新增一個 <ItemLink id="controller" />.

與配備控制器的網路不同， [智慧線纜](../items-blocks-machines/cables.md) 在自組網路上將顯示數量
全網使用的通道數，而不是流經該特定線纜的通道數。

在使用臨時網路時，每個裝置都會
在整個網路中只使用1個通道。 這與 <ItemLink id="controller" /> 基於……分配通道
最短路徑。

## 設計

正如之前在……中提到的 [頻道路由](channels.md#channel-routing)，最好將你的網路設計為樹狀結構，緻密線纜從控制器分出，普通線纜
從緻密線纜分出，以及 [裝置](../ae2-mechanics/devices.md) 以8個或更少的數量聚集在普通線纜上。

以下是一個反面示例：

沿著頻道路徑，

1. 緊接控制器向右輸出，我們被限制在8個通道，因為驅動器表現得像一根普通線纜。
然而，由於我們在這裡沒有使用智慧線纜，因此無法看到正在使用多少個頻道。 剩餘8個頻道。
2. 驅動器佔用一個通道。
剩餘7個頻道。
3. 2個頻道向上連線到終端。
剩餘5個頻道。
4. 繼續向右，該介面會佔用另一個通道。
剩餘4個頻道。
5. 1個頻道向上連線到樣板供應器。
剩餘3個頻道。
6. 繼續向右，1個通道向上連線至匯入匯流排。
剩餘2個頻道。
7. 給組裝機供料的樣板供應器叢集只獲得2個通道，因此有2個供應器沒有分配到通道。

歸根結底，問題在於通道出現了瓶頸，沒有深思熟慮通道將如何分配。

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/bad_network_structure.snbt" />

<LineAnnotation color="#33ff33" from="6.5 .5 1.5" to="6 .5 1.5" alwaysOnTop={true} thickness="0.4">
  32通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="6 .5 1.5" to="5.5 .5 1.5" alwaysOnTop={true} thickness="0.2">
  8通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 .5 1.5" to="5.5 1.5 1.5" alwaysOnTop={true} thickness="0.1">
  2通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 .5 1.5" to="5.5 .3 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 1.5 1.5" to="5.5 2.5 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 2.5 1.5" to="5.5 2.5 1.1" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 .5 1.5" to="4.5 .5 1.5" alwaysOnTop={true} thickness="0.158">
  5通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="4.5 .5 1.5" to="4.5 .3 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="4.5 .5 1.5" to="4.5 1.5 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="4.5 .5 1.5" to="3.5 .5 1.5" alwaysOnTop={true} thickness="0.122">
  3通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="3.5 .5 1.5" to="3.5 2.5 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="3.5 2.5 1.5" to="3.7 2.5 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="3.5 .5 1.5" to="1.5 .5 1.5" alwaysOnTop={true} thickness="0.1">
  2通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="1.5 0.5 1.5" to="1.5 0.3 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="1.5 0.5 1.5" to="0.5 0.5 1.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#33ff33" from="0.5 0.5 1.5" to="0.5 0.5 0.5" alwaysOnTop={true} thickness="0.071">
  1通道
</LineAnnotation>

<LineAnnotation color="#ff3333" from="0.5 1.5 1.5" to="0.5 1.3 1.5" alwaysOnTop={true} thickness="0.071">
  無通道
</LineAnnotation>

<LineAnnotation color="#ff3333" from="1.5 1.5 0.5" to="1.5 1.3 0.5" alwaysOnTop={true} thickness="0.071">
  無通道
</LineAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

---

這是一個良好結構的示例：

<GameScene zoom="2.5" interactive={true}>
  <ImportStructure src="../assets/assemblies/treelike_network_structure.snbt" />

    <BoxAnnotation color="#dddddd" min="6.9 0 4.9" max="9.1 4 7.1" thickness="0.05">
        請注意，樣板供應器是按每8個一組分開的。
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="5 4 4" max="8 5 5" thickness="0.05">
        兩根充滿通道的普通線纜匯聚意味著你需要一根緻密線纜。
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="5 0 13" max="8 1 14" thickness="0.05">
        使用不同的線纜顏色可以防止相鄰的線纜連線。
    </BoxAnnotation>


  <IsometricCamera yaw="315" pitch="30" />
</GameScene>

## 頻道模式

適用於 Minecraft 1.18 的 AE2 10.0.0 版本引入了新的選項，用於更改 AE2 頻道在你的世界中的運作方式。
在常規設定部分有一個新的配置選項(`channels`）控制此選項，以及一個新的遊戲內
命令供管理員在遊戲內更改模式和配置。 命令是 `/ae2 channelmode <mode>`
來更改它，以及 `/ae2 channelmode` 來顯示當前模式。 當在遊戲內更改模式時，所有現有的終端都將
重啟並立即使用新模式。

這復活並改進了 Minecraft 1.12 中可用的選項，併為
那些想要更輕鬆的遊戲體驗但又不想完全移除該機制的玩家。

下表列出了配置檔案和命令中可用的模式。

| 設定    | 描述                                                                                                                                                                                                                               |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `default`  | 標準模式具有本網站通篇所述的線纜頻道容量和臨時網路功能                                                                                                                           |
| `x2`       | 所有通道容量翻倍（普通線纜為16，緻密線纜為64，臨時網路支援16通道）                                                                                                                           |
| `x3`       | 所有通道容量增至三倍（普通線纜為24，緻密線纜為92，臨時網路支援24通道）                                                                                                                           |
| `x4`       | 所有通道容量增至四倍（普通線纜為32，緻密線纜為128，臨時網路支援32通道）                                                                                                                       |
| `infinite` | 所有頻道限制均已移除。 控制器仍然會降低終端的能耗 *顯著地*. 智慧線纜只會在完全關閉（不承載通道）和完全開啟（承載1個或更多通道）之間切換。 |