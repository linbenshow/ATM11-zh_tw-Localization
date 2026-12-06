---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "介面"
  icon: interface
  position: 210
categories:
- devices
item_ids:
- ae2:interface
- ae2:cable_interface
---

# 該介面

<Row gap="20">
<BlockImage id="interface" scale="8" />
<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/cable_interface.snbt" />
</GameScene>
</Row>

介面的作用就像一個小型箱子和一個流體儲罐，可以從 [網路儲存](../ae2-mechanics/import-export-storage.md)
取決於你將其設定為在欄位中保持庫存的內容。 它會在單個遊戲刻內嘗試完成，因此可以用
或從最多9組物品中匯入/匯出，如果你有高速物品管道，它是一種快速的匯入匯出方式。

另一個有用的特性是，雖然大多數流體儲罐只能儲存1種流體，但介面最多可以儲存9種流體，此外還能儲存物品。
它們本質上只是帶有一些額外功能的箱子/多流體儲罐，你可以透過保持
它們未連線到任何網路來禁用這些額外功能。
因此，它們在某些特定情況下很有用，比如你想儲存少量的一堆不同物品。

## 介面的內部工作原理

如前所述，介面本質上是一個帶有一些超級厲害的 <ItemLink id="import_bus" /> 和
<ItemLink id="export_bus" /> 連線，帶有大量 <ItemLink id="level_emitter" />.

<GameScene zoom="3" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_internals.snbt" />

  <BoxAnnotation color="#dddddd" min="1.3 0.3 1.3" max="9.7 1 1.7">
        一組儲存狀態發信器，用於控制請求的儲存數量
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/level_emitter.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 4 1.3" max="9.7 4.7 1.7">
        一組儲存狀態發信器，用於控制請求的儲存數量
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/level_emitter.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 1.3 1.3" max="9.7 2 1.7">
        一堆超級匯入匯流排，每個遊戲刻可傳輸1組物品
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/import_bus.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 3 1.3" max="9.7 3.7 1.7">
        一堆超級匯出匯流排，每個遊戲刻可傳輸1組物品
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/export_bus.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 1" max="10 3 2">
        9個獨立的內部欄位
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="15" />
</GameScene>

## 特殊互動

介面與其他AE2 [裝置](../ae2-mechanics/devices.md):

一個 <ItemLink id="storage_bus" /> 在未配置的介面上，將顯示整個 [網路儲存](../ae2-mechanics/import-export-storage.md)
其網路的物品暴露給儲存匯流排的網路，就像介面的網路是一個儲存匯流排所放置的大箱子一樣。
在介面的過濾欄位中設定要補貨的物品會禁用此功能。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_storage.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

樣板供應器與介面在 [子網](../ae2-mechanics/subnetworks.md)：如果介面未配置
供應器將完全跳過介面並直接推送到該子網的 [儲存](../ae2-mechanics/import-export-storage.md),
跳過介面且不使用配方批次填充它，更重要的是，在儲存中有空間之前不插入下一批次。

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        介面（必須是扁平的，不能是完整方塊）
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        儲存匯流排
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        你想要提供樣板的地方（多臺機器，或1臺機器的多個面）
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

## 變體

介面有 2 種不同的變體：普通型和平面型/[子元件](../ae2-mechanics/cable-subparts.md). 這會影響從哪些特定面訪問其容器
拉取物品，並且它們提供網路連線。

*   普通介面允許物品從所有面推入、拉出以及訪問其容器，並且像大多數 AE2 機器一樣，充當
    就像一根向所有面提供網路連線的線纜。

*   扁平介面是 [線纜部件](../ae2-mechanics/cable-subparts.md)，因此多個可以放置在同一根線纜上，從而實現緊湊的佈局。
    它們允許物品從其正面推入、拉出和訪問其容器，但在其正面不提供網路連線。

介面可以在合成終端中在普通和扁平之間切換。

## 設定

介面上方的欄位決定了介面要在其內部儲存什麼物品。 當物品被放入
它們上面或從JEI/REI拖拽時，會出現一把扳手，讓你設定數量。

手持流體容器（如桶或儲罐）右鍵，可將該流體設定為過濾器，而不是桶或儲罐物品。

當你將一個欄位設定為再儲存模式時，它也會阻止外部機器向該欄位插入其他任何物品。

## 升級卡

介面支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> 讓匯流排根據耐久度進行過濾，和/或忽略物品NBT
*   <ItemLink id="crafting_card" /> 讓介面向你的 [自動合成](../ae2-mechanics/autocrafting.md)
    系統以獲取其所需的物品。 如果可能，它會先從儲存中拉取物品，然後再發出請求
    以便合成新物品。

## 優先順序

點選 GUI 右上角的扳手即可設定優先順序。 優先順序較高的介面會優先獲得物品
比優先順序較低的介面先獲得，

## 配方

<Recipe id="network/blocks/interfaces_interface" />

<RecipeFor id="cable_interface" />
