---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "樣板供應器"
  icon: pattern_provider
  position: 210
categories:
- devices
item_ids:
- ae2:pattern_provider
- ae2:cable_pattern_provider
---

# 樣板供應器

<Row gap="20">
<BlockImage id="pattern_provider" scale="8" />
<BlockImage id="pattern_provider" p:push_direction="up" scale="8" />
<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/cable_pattern_provider.snbt" />
</GameScene>
</Row>

樣板提供器是你的自動化合成 [自動合成](../ae2-mechanics/autocrafting.md) 系統與外部世界互動。 它們將原料推入
它們的 [樣板](patterns.md) 到相鄰容器中，並且物品可以插入其中以便將其插入網路。 通常
可以透過管道將機器的輸出接回附近的樣板供應器（通常是推送原料的那個）來節省一個通道
而不是使用 <ItemLink id="import_bus" /> 將機器的輸出拉入網路。

值得注意的是，由於它們直接從 [合成儲存器](crafting_cpu_multiblock.md#crafting-storage) 在合成器CPU中，它們
實際上永遠不會在其容器中包含材料，因此你無法從它們匯出物品。 你必須讓供應器推送
到另一個容器（如木桶）然後從中透過管道輸出。

另外需要注意的是，供應器必須一次性推出所有的合成材料，它不能推出半批次的材料。 這很有用
來利用。

樣板供應器與介面在 [子網](../ae2-mechanics/subnetworks.md)：如果介面未被修改（請求槽中沒有物品）
供應器將完全跳過介面並直接推送到該子網的 [儲存](../ae2-mechanics/import-export-storage.md),
跳過介面且不向其填入配方批次，更重要的是，在機器中有空間之前不會插入下一批次。
這與阻擋模式配合良好，供應器將監控機器中的原料欄位，而不是介面中的欄位。

例如，此裝置會將待冶煉物品和燃油直接推入熔爐中對應的欄位。
你可以使用它來向機器的多個面或向多臺機器進行樣板供應。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/furnace_automation.snbt" />

<BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (1) 樣板供應器：使用賽特斯石英扳手設定的方向變體，配備相關的處理樣板。

        ![鐵樣板](../assets/diagrams/furnace_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (2) 介面：處於預設配置。
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="1.3 2 1">
        (3) 儲存匯流排 #1：已過濾為僅限煤。
        <ItemImage id="minecraft:coal" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 2 0" max="1 2.3 1">
        (4) 儲存匯流排 #2：設定為過濾黑名單煤炭，使用了一張反相卡。
        <Row><ItemImage id="minecraft:coal" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

這是向多臺機器供應的通用示意圖

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        介面（必須是平面型，不能是完整方塊）
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        儲存匯流排
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        你想要透過樣板供應的目標位置
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

支援多個具有相同樣板的樣板供應器，它們會並行工作。

樣板供應器會嘗試將其批次輪詢分配到其所有面，從而並行使用所有連線的機器。

## 變體

樣板供應器有 3 種不同的變體：普通型、定向型和平面/[子元件](../ae2-mechanics/cable-subparts.md). 這會影響它們推送到
合成材料推送到……、接收物品……以及提供網路連線。

* 普通的模式供應器會將原料推送到所有面，從所有面接收輸入，並且像大多數 AE2 機器一樣，充當
    像一根提供 [網路連線](../ae2-mechanics/me-network-connections.md) 向所有面。

* 定向樣板供應器是透過使用 <ItemLink id="certus_quartz_wrench" /> 在普通樣板供應器上更改其
    方向。 它們只將材料推送到選定面，從所有面接收輸入，並且特別是不提供
  [網路連線](../ae2-mechanics/me-network-connections.md) 在選定面上。 這允許它們在不連線網路的情況下推送到應用能源2機器，如果你想要建立子網。

* 平面樣板供應器是 [線纜部件](../ae2-mechanics/cable-subparts.md)，因此多個可以放置在同一根線纜上，從而實現緊湊的佈局。
    它們的作用類似於定向樣板供應器上的選定面，提供樣板，接收輸入，以及 **不**
    提供 [網路連線](../ae2-mechanics/me-network-connections.md) 在其表面。

樣板供應器可以在合成終端中在普通和平板形態之間切換。

## 設定

樣板供應器具有多種模式：

*   **阻擋模式** 如果已經有
    機器中的原料。
*   **鎖定合成** 可以在各種紅石條件下鎖定供應器，或者直到
    上一次合成的物品被插入到該特定的樣板供應器中。
*   供應器可以顯示或隱藏在 <ItemLink id="pattern_access_terminal" />.

## 優先順序

點選 GUI 右上角的扳手即可設定優先順序。 如果有多個 [樣板](patterns.md)
對於同一種物品，優先順序較高的供應器中的樣板將優先於優先順序較低的供應器中的樣板被使用，
除非網路沒有更高優先順序樣板的原料。

## 一個常見的誤區

由於某種原因，人們一直這樣做，我不明白為什麼，但我把它寫在這裡希望能有所幫助。 （也許
人們誤以為 <ItemLink id="export_bus" /> 是物品離開網路的唯一途徑，不瞭解
樣板供應器也會匯出物品）

這不會如你所願地工作。 正如在 [線纜](cables.md)，線纜不是物品管道，它們沒有內部
容器，供應器將不會推送到它們裡面。

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/assemblies/provider_misconception_1.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 3" max="2 1 4">
        不是高爐
  </BoxAnnotation>

  <IsometricCamera yaw="95" pitch="5" />
</GameScene>

由於樣板提供器沒有可供推送的目標，它將
無法正常運作。 它在這裡的作用僅相當於一根線纜，連線 <ItemLink id="export_bus" /> 到
網路。

供應器也不會以某種方式通知 <ItemLink id="export_bus" /> 匯出什麼，輸出匯流排只會匯出
你放入其過濾器中的所有物品。

我們在這裡本質上做的是這樣：

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/assemblies/provider_misconception_2.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 3" max="2 1 4">
        不是高爐
  </BoxAnnotation>

  <IsometricCamera yaw="95" pitch="5" />
</GameScene>

你可能真正想要製作的是這個，樣板供應器可以將其樣板的內容匯出至
相鄰的機器：

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/assemblies/provider_misconception_3.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 3" max="2 1 4">
        不是高爐
  </BoxAnnotation>

  <IsometricCamera yaw="95" pitch="5" />
</GameScene>

## 與分子裝配室搭配使用

<ItemLink id="molecular_assembler" /> 基本上就像任何其他機器一樣。 它們有一個可以插入物品的
其中的容器，然後對該容器內的物品執行操作，最後，像許多機器一樣，將結果推送到
相鄰容器。 因此，它們應該像任何其他機器一樣與供應器配合使用，但有一點補充：

裝配機可以從 <ItemLink id="crafting_pattern" />, <ItemLink id="smithing_table_pattern" />，或 <ItemLink id="stonecutting_pattern" />
直接插入到裝配機中的。
這在裝配線中很有用，但必須為每個合成配方配備專用的裝配機會很煩人。

因此，樣板供應器與裝配機具有特殊的功能，它們可以將樣板資料連同材料一起傳送。
這樣，你只需將一個裝配機放在樣板供應器旁邊，供應器就可以利用該裝配機處理其所有的
合成、鍛造和切石樣板。

真的就這麼簡單，只需將樣板放入供應器中：

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/assembler_tower.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

*請注意它恰好有8個供應器，這也是能透過單個裝配機、供應器或匯流排路由的最大頻道數。
非緻密線纜。*

## 配方

<RecipeFor id="pattern_provider" />

<RecipeFor id="cable_pattern_provider" />
