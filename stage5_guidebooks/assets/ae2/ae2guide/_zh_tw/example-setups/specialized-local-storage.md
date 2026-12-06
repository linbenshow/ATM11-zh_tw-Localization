---
navigation:
  parent: example-setups/example-setups-index.md
  title: "專用本地儲存"
  icon: drive
---

# 專用本地儲存

利用介面的其中一種 [介面的特殊行為](../items-blocks-machines/interface.md#special-interactions)，一個
[子網路](../ae2-mechanics/subnetworks.md) 可以將其儲存的內容呈現給主網路，但無法
檢視主網路的儲存，並且僅佔用 1 個 [頻道](../ae2-mechanics/channels.md).

這對於某些農場的本地儲存非常有用，這樣物品就不會溢位到你的主儲存中。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/local_storage.snbt" />

<BoxAnnotation color="#dddddd" min="4 0 0" max="5 2 1">
        （1）某種匯入物品的方法（在此例中為介面）
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 0 0" max="4 1 1">
        (2) 儲存元件：裡面有一些儲存元件。這些儲存元件應當被過濾為農場產出的任何物品。
        這些儲存元件可以裝有均分卡和溢位銷燬卡。
        <Row><ItemImage id="item_storage_cell_4k" scale="2" /> <ItemImage id="equal_distribution_card" scale="2" /> <ItemImage id="void_card" scale="2" /></Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 1 0" max="4 2 0.3">
        (3) 合成終端：這可以檢視子網上儲存元件的內容，但無法檢視主網路儲存的內容。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0 0" max="2.3 1 1">
        (4) 介面 #2：在其預設配置下。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1.7 0 0" max="2 1 1">
        (5) 儲存匯流排：設定的優先順序高於主儲存，可以被過濾為農場產出的任何物品。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 2 0.3">
        合成終端：這可以同時檢視主網路儲存的內容 *和* 子網路。
  </BoxAnnotation>

<DiamondAnnotation pos="0 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配置介面

* 第一個 <ItemLink id="interface" /> （1）僅從你擁有的任意農場接收物品，並將其推入子網路。
* 該 <ItemLink id="drive" /> (2) 有一些 [儲存元件](../items-blocks-machines/storage_cells.md) 裡面有 這些儲存元件應當是
  [分割槽](../items-blocks-machines/cell_workbench.md) 為農場產出的物品。
  這些儲存元件可以擁有 <ItemLink id="equal_distribution_card" /> 和 <ItemLink id="void_card" />.
* 第二個 <ItemLink id="interface" /> （4）處於其預設配置介面中。
* 該 <ItemLink id="storage_bus" /> 將其 [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 設定
  高於主儲存。 它可以被過濾為農場產出的任何物品。

## 工作原理

* 該 <ItemLink id="interface" /> 子網上的顯示 <ItemLink id="storage_bus" /> 在主網路上的內容
該 <ItemLink id="drive" />. 這意味著儲存匯流排可以直接從驅動器內的儲存元件中提取物品或將物品推入其中。
* 儲存匯流排被設定為高 [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 以便物品優先
  被放回子網，而不是你的主儲存中。
* 重要的是，如果子網路中的儲存元件已滿，物品將不會溢位到主網路中。 如果農場屬於某種型別
當它堵塞時會中斷， <ItemLink id="void_card" /> 可以用來刪除多餘的物品。 
* 如果農場產出多種物品， <ItemLink id="equal_distribution_card" /> 可以防止一種物品填滿所有儲存元件
並且不允許其他物品被儲存。