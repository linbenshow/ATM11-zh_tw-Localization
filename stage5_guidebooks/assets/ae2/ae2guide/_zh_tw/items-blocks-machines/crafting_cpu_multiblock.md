---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "合成CPU多方塊結構（儲能盒，處理核心，監控器，單元）"
  icon: 1k_crafting_storage
  position: 210
categories:
- devices
item_ids:
- ae2:1k_crafting_storage
- ae2:4k_crafting_storage
- ae2:16k_crafting_storage
- ae2:64k_crafting_storage
- ae2:256k_crafting_storage
- ae2:crafting_accelerator
- ae2:crafting_monitor
- ae2:crafting_unit
---

# 合成器CPU

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/crafting_cpus.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<Row>
  <BlockImage id="1k_crafting_storage" scale="4" />

  <BlockImage id="crafting_accelerator" scale="4" />

  <BlockImage id="crafting_monitor" scale="4" />

  <BlockImage id="crafting_unit" scale="4" />
</Row>

合成CPU管理合成請求/任務。 它們在執行多步驟的合成任務時儲存中間產物，
正在執行，並且影響任務的大小，以及在某種程度上影響完成的快慢。 參見 [自動合成](../ae2-mechanics/autocrafting.md)
以獲取更多詳細資訊。

每個合成CPU處理1個請求或任務，所以如果你想同時請求一個運算處理器和256個平滑石頭，你需要2個CPU多方塊結構。

它們可以被設定為處理來自玩家、自動化（輸出匯流排和介面）的請求，或兩者兼有。

右鍵點選它會開啟一個合成狀態介面，你可以在其中檢視CPU正在處理的合成任務的進度。

## 設定

*   CPU可以被設定為僅接受來自玩家、僅接受來自自動化（例如 <ItemLink id="export_bus" /> 用
    <ItemLink id="crafting_card" />），或兩者兼有。

## 搭建

合成CPU是多方塊結構，必須是沒有空隙的實心長方體。 它們由多個元件組成。

每個 CPU 必須包含至少 1 個合成儲存方塊（而最低可用的 CPU 實際上僅由單個 1k 合成儲存器組成）。

# 合成單元

<BlockImage id="crafting_unit" scale="4" />

（可選）合成單元僅僅是填充CPU的空間以使其成為一個實心的長方體，如果你沒有足夠的
其他元件的 它們也是其他元件的基礎原料。

<RecipeFor id="crafting_unit" />

# 合成儲存器

<Row>
  <BlockImage id="1k_crafting_storage" scale="4" />

  <BlockImage id="4k_crafting_storage" scale="4" />

  <BlockImage id="16k_crafting_storage" scale="4" />

  <BlockImage id="64k_crafting_storage" scale="4" />

  <BlockImage id="256k_crafting_storage" scale="4" />
</Row>

（必需）合成儲存器提供所有標準的元件大小（1k、4k、16k、64k、256k）。 它們儲存原料並
合成中涉及的中間產物，因此CPU需要更大或更多的儲存空間來處理合成任務
含有更多原料的

<Column>
  <Row>
    <RecipeFor id="1k_crafting_storage" />

    <RecipeFor id="4k_crafting_storage" />

    <RecipeFor id="16k_crafting_storage" />
  </Row>

  <Row>
    <RecipeFor id="64k_crafting_storage" />

    <RecipeFor id="256k_crafting_storage" />
  </Row>
</Column>

# 並行處理單元

<BlockImage id="crafting_accelerator" scale="4" />

（可選）合成並行處理器會讓系統從 <ItemLink id="pattern_provider" /> 更頻繁
透過讓 CPU 執行得更快。
這使它們能夠跟上處理速度較快的機器。 一個例子是被
<ItemLink id="molecular_assembler" /> 能夠比單個組裝機處理得更快地推送原料，從而
並將原料批次分配給周圍的組裝機。

一些複雜的配方包含多個可以並行執行的步驟，例如在製作書櫥時同時製作木板和書。
在合成狀態介面中（可透過右鍵點選合成儲存器或在 [終端](terminals.md)中的錘子圖示可見），這些
步驟都將顯示為“已計劃”。 每個額外的處理核心都允許再多並行執行一個這樣的步驟（從而顯示為“合成中”）。
然而，這並不那麼重要，因為你通常純粹為了插入速度而擁有比配方中可並行執行的步驟更多的處理核心。

<RecipeFor id="crafting_accelerator" />

# 合成監控器

<BlockImage id="crafting_monitor" scale="4" />

（可選）合成監控器顯示CPU當前正在處理的任務。
螢幕可以用 <ItemLink id="color_applicator" />.

<RecipeFor id="crafting_monitor" />
