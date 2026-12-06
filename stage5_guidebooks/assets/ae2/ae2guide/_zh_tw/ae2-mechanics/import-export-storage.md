---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "匯入、匯出和儲存"
---

# 匯入、匯出和儲存

**你的ME系統和外部世界**

AE2中的一個重要概念是網路儲存。 它是儲存網路內容的地方，
通常 [儲存元件](../items-blocks-machines/storage_cells.md) 或者任何 <ItemLink id="storage_bus" />
連線到。 大多數 AE2 [裝置](../ae2-mechanics/devices.md) 會以某種方式與其互動。

例如，

*   <ItemLink id="import_bus" /> 將物品推入網路儲存
*   <ItemLink id="export_bus" /> 從網路儲存拉取物品
*   <ItemLink id="interface" /> 既從網路儲存拉取也向網路儲存推送物品
*   [終端](../items-blocks-machines/terminals.md) 當你放入或取出物品時，會向網路儲存存入或取出物品，或者用於補充合成槽
*   <ItemLink id="storage_bus" /> 並不真正地推入或拉取儲存，它們推入或拉取連線的容器
    以將其用作網路儲存（所以實際上其他裝置推入或拉取 *它們*)

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/import_export_storage.snbt" />

  <BoxAnnotation color="#dddddd" min="8 1 1" max="9 1.3 2">
        輸入匯流排會將物品從它們所指向的容器匯入到網路儲存中
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="8 2 1" max="9 3 1.3">
        從你的物品欄將物品放入終端被視為網路將其匯入
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="7 0 1" max="8 1 2">
        如果該欄位未配置為保留任何物品，或者其中的物品多於配置的保留數量，介面將從它們的內部容器匯入
        物品，以便向其中推入物品從而存入網路
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="6 0 1" max="7 1 2">
        樣板供應器將從它們的內部返回槽容器匯入，以便向其中推入物品從而存入網路
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 1" max="5 2 2">
        驅動器將放入的儲存元件作為網路儲存
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 1" max="4 1.3 2">
        儲存匯流排會將它們所指向的容器作為網路儲存使用
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 1 1" max="2 1.3 2">
        輸出匯流排會將物品從網路儲存匯出到它們所指向的容器中
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 1" max="2 3 1.3">
        從終端中取出物品被視為網路將其匯出
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 1 1" max="1 2 2">
        如果該欄位被配置為庫存物品，介面將匯出到它們的內部容器
        以便從中拉取物品從而從網路中提取
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

在設計自動化時，記住推入和拉取網路儲存的動作/事件是很重要的
和物流設施。

## 儲存優先順序

可以透過點選某些 GUI 右上角的扳手來設定優先順序。
進入網路的物品將從最高優先順序的儲存開始，
它們的第一個目的地，在兩個儲存具有相同優先順序的情況下，
如果某個儲存已包含該物品，它們將優先使用該儲存而非其他
other. 任何白名單中的元件將被視為已經含有該物品
當與其他儲存處於同一優先順序組時。 從儲存中移出的物品將
從優先順序最低的儲存中移除。 這種優先順序系統意味著當物品被存入和取出時
從網路儲存中取出物品時，高優先順序的儲存會被填滿，而低優先順序的儲存會被清空。
