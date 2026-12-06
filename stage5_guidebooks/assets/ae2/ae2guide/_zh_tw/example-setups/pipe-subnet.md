---
navigation:
  parent: example-setups/example-setups-index.md
  title: "物品/流體“管道”子網"
  icon: storage_bus
---

# 物品/流體“管道”子網

用AE2模擬物品和/或流體管道的一種簡單方法 [裝置](../ae2-mechanics/devices.md)，適用於任何你會使用物品或流體管道的場景。
這包括將合成的產物返回到 <ItemLink id="pattern_provider" />.

通常有兩種不同的方法可以實現這一點：

## 輸入匯流排 -> 儲存匯流排

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_storage_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        (1) 匯入匯流排：可以設定過濾器。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        (2) 儲存匯流排：可過濾。此匯流排（以及其他你想用作目的地的儲存匯流排）
        必須是網路上唯一的儲存。
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#00ff00">
        源
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#00ff00">
        目的地
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

該 <ItemLink id="import_bus" /> (1) 從來源容器匯入物品或流體，並嘗試將其存入 [網路儲存](../ae2-mechanics/import-export-storage.md).
由於網路上唯一的儲存是 <ItemLink id="storage_bus" /> (2)（這就是為什麼這是一個子網而不是在你的主網路上），物品或流體
被放置在目標容器中，從而完成傳輸。 能量透過 <ItemLink id="quartz_fiber" />.
輸入匯流排和儲存匯流排都可以進行過濾，但如果未應用過濾器，該裝置將傳輸其能訪問的所有物品。
此設定同樣適用於多個輸入匯流排和多個儲存匯流排。

## 儲存匯流排 -> 輸出匯流排

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/storage_export_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        (1) 儲存匯流排：可過濾。此匯流排（以及其他你想用作來源的儲存匯流排）
        必須是網路上唯一的儲存。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        (2) 匯出匯流排：必須設定過濾器。
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#00ff00">
        源
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#00ff00">
        目的地
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

該 <ItemLink id="export_bus" /> 在目標容器上嘗試從 [網路儲存](../ae2-mechanics/import-export-storage.md).
由於網路上唯一的儲存是 <ItemLink id="storage_bus" /> （這就是為什麼這是一個子網路而不是在你的主網路上），物品或流體
從來源容器中被拉出，從而完成傳輸。 能量透過 <ItemLink id="quartz_fiber" />.
由於輸出匯流排必須經過過濾才能工作，此設定僅在你過濾輸出匯流排後才有效。
此設定同樣適用於多個儲存匯流排和多個輸出匯流排。

## 無效的裝置 (輸入匯流排 -> 輸出匯流排)

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_export_pipe.snbt" />

<BoxAnnotation color="#dd3333" min="3.7 0 0" max="4 1 1">
        匯入匯流排：由於該網路沒有儲存，因此沒有可供其匯入的目標位置。
  </BoxAnnotation>

<BoxAnnotation color="#dd3333" min="1 0 0" max="1.3 1 1">
        (2) 匯出匯流排：由於該網路沒有儲存，因此沒有可供其匯出的物品。
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#ff0000">
        源
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#ff0000">
        目的地
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

僅有一個匯入匯流排和一個匯出匯流排的設定將無法工作。 匯入匯流排將嘗試從源容器拉取
並將物品或流體儲存在網路儲存中。 匯出匯流排將嘗試從網路儲存中拉取，並將
目標容器中的物品或流體。 然而由於此網路 **沒有儲存**，匯入匯流排無法匯入
並且匯出匯流排無法匯出，所以什麼也不會發生。

## 透過 1 個面進行輸入和輸出

假設你有一臺機器，可以透過 1 個面接收輸入並拉取輸出。 （像一個 <ItemLink id="charger" />)
你可以透過結合這2種管道子網的方法，既推入原料又取出產物：

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_storage_export_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="4 1 1" max="5 1.3 2">
        (1) 匯入匯流排：可以設定過濾器。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 1 1" max="3 1.3 2">
        (2) 儲存匯流排：可過濾。此匯流排（以及其他你想推拉物品的儲存匯流排）
        必須是網路上唯一的儲存。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0 1" max="3 1 2">
        (3) 您想要存入和取出物品的物品：在此例中為充電器。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 1" max="1 1.3 2">
        (4) 匯出匯流排：必須設定過濾器。
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 1.5" color="#00ff00">
        源
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 1.5" color="#00ff00">
        目的地
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 介面

事實證明，除了輸入匯流排和輸出匯流排之外，還有 [裝置](../ae2-mechanics/devices.md) 除了將物品推送進去的輸入匯流排和輸出匯流排之外
並將物品從 [網路儲存](../ae2-mechanics/import-export-storage.md)!
這裡相關的是 <ItemLink id="interface" />. 如果插入了介面未設定為儲備的物品，介面將
將其推入網路儲存，我們可以像利用匯入匯流排 -> 儲存匯流排管道那樣利用這一點。 將介面設定為
補貨某些物品時，會將其從網路儲存中拉出，類似於儲存匯流排 -> 匯出匯流排管道。 介面可以被設定為
儲存某些東西而不儲存其他東西，允許你透過儲存匯流排遠端推拉物品，如果你出於某種原因想要這樣做的話。

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/interface_pipes.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        介面
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        儲存匯流排
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.7 0 2" max="4 1 3">
        儲存匯流排
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 2" max="1 1.3 3">
        介面
  </BoxAnnotation>

<IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 一對多和多對一（以及多對多）

當然，你不必只使用一個 <ItemLink id="import_bus" /> 或 <ItemLink id="export_bus" /> 或 <ItemLink id="storage_bus" />

<GameScene zoom="3" background="transparent">
<ImportStructure src="../assets/assemblies/many_to_many_pipe.snbt" />

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

## 供應到多個位置

綜上所述，我們可以推匯出一種從一個 <ItemLink id="pattern_provider" /> 面到許多不同的
位置，比如一組機器，或者一臺機器的幾個不同面。

我們不想要一根 輸入 -> 儲存 管道或一根 儲存 -> 輸出 管道，因為 <ItemLink id="pattern_provider" /> 從不
實際包含原料。 相反，提供器 *推入* 原料推入相鄰的容器，因此我們需要一些 
相鄰容器外，還可以匯入物品。

這聽起來像…… 一個 <ItemLink id="interface" />!
請確保供應器處於定向或扁平子部件模式，且/或介面處於扁平子部件模式，這樣兩者就不會組成網路
連線。

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        介面（必須是平面型，不能是完整方塊）
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        儲存匯流排
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        你想要提供樣板的地方（多臺機器，或1臺機器的多個面）
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>