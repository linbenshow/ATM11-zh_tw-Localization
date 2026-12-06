---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "自動合成"
  icon: pattern_provider
---

# 自動合成

### 那個大傢伙

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/autocraft_setup_greebles.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

自動合成是 AE2 的主要功能之一。 無需手動製作每種中間成分的確切數量
並像某種 *平民*，你可以讓你的ME系統替你完成。 或者自動合成物品並將其匯出到某處。
或者透過巧妙的湧現行為自動保持特定數量的物品庫存 它也適用於流體，並且，如果你有
針對額外模組材料型別的某些附屬模組，例如通用機械氣體，這些材料也是如此。 這非常棒。

這是一個相當複雜的話題，所以坐穩了，我們開始吧。

一個自動化合成設定由3個部分組成：
- 傳送合成請求的裝置
- 合成器CPU
- 該 <ItemLink id="pattern_provider" />.

過程如下：

1.  某物建立了一個合成請求。 這可以是你點選終端中某個可自動合成物品的操作
    或透過裝有合成卡片的輸出匯流排或介面，請求它們被設定為輸出/庫存的物品之一。

*   (**IMPORTANT:** 使用你繫結到“選取方塊”的按鍵（通常是滑鼠中鍵）來請求合成你已經擁有的物品，這可能會與物品欄整理類模組產生衝突），

2.  ME系統計算滿足請求所需的材料和前置合成步驟，並將它們儲存在選定的合成器CPU中

3.  該 <ItemLink id="pattern_provider" /> 具有相關 [樣板](../items-blocks-machines/patterns.md) 將樣板中指定的成分推送到任何相鄰的容器。
    對於工作臺配方（一種“合成樣板”），這將是一個 <ItemLink id="molecular_assembler" />.
    對於非合成配方（即“處理樣板”），這將是某個其他方塊或機器，或是複雜的紅石控制裝置。

4.  合成的結果會透過某種方式返回系統，無論是透過匯入匯流排、介面，還是將結果推回樣板供應器。
    **請注意，必須發生“物品進入系統”事件，你不能只是將結果透過管道輸入到帶有 <ItemLink id="storage_bus" /> 在上面**

5.  如果該合成是請求中另一個合成的先決條件，物品將儲存在該合成 CPU 中，然後用於該合成。

## 迴圈合成

<ItemImage id="minecraft:netherite_upgrade_smithing_template" scale="4" />

自動合成演算法有一件事 *無法* 無法處理的是迴圈合成。 例如，像這樣的複製配方
“1紅石粉 = 2紅石粉”，來自將紅石扔進植物魔法魔力池。 另一個例子是鍛造模板
在原版 Minecraft 中。 然而，有一種 [一種處理這些配方的方法。](../example-setups/recursive-crafting-setup.md)

# 模具

<ItemImage id="crafting_pattern" scale="4" />

樣板是在 <ItemLink id="pattern_encoding_terminal" /> 由空白樣板製成。

針對不同的事物，有幾種不同型別的樣板：

*   <ItemLink id="crafting_pattern" /> 編碼由工作臺製作的配方。 它們可以直接放入 <ItemLink id="molecular_assembler" /> 使其
    只要獲得原料就合成結果，但它們的主要用途是在 <ItemLink id="pattern_provider" /> 在分子裝配室旁邊
    在這種情況下，樣板供應器有特殊行為，會將相關的樣板連同原料一起傳送到相鄰的裝配室。
    由於裝配室會將合成結果自動彈出至相鄰容器，因此只需在樣板供應器上放置一個裝配室即可實現樣板合成的自動化。

***

*   <ItemLink id="smithing_table_pattern" /> 與合成樣板非常相似，但它們編碼的是鍛造臺配方。 它們也可以透過樣板
    提供器和分子裝配室中，並且以完全相同的方式運作。 事實上，合成、鍛造和切石樣板可以
    用於相同的安裝中。

***

*   <ItemLink id="stonecutting_pattern" /> 與合成樣板非常相似，但它們編碼的是切石機配方。 它們也可以透過樣板
    提供器和分子裝配室中，並且以完全相同的方式運作。 事實上，合成、鍛造和切石樣板可以
    用於相同的安裝中。

***

*   <ItemLink id="processing_pattern" /> 是自動合成靈活性的主要來源。 它們是最通用的型別，簡單地
    意思是“如果一個樣板供應器將這些原料推送到相鄰的容器中，ME 系統將會在
    不久的將來或遙遠的將來"。 它們是你與幾乎所有升級模組機器，或熔爐等裝置進行自動合成的方式。 因為它們如此
    通用且不關心推入原料和接收結果之間發生了什麼，你可以做一些非常奇特的事情，比如輸入
    原料送入一整條複雜的工廠生產鏈，由其整理各種物品，從無限產出
    的農場中獲取其他原料，甚至列印整部《蜜蜂總動員》的劇本…… ME系統並不在意這些，只要它能得到樣板指定的產物即可。 事實上，
    它甚至不在意原料與產物之間是否有任何關聯。 你可以編碼一個類似“1個櫻花木板 ⇒ 1個地獄之星”的樣板，並讓
    你的凋零農場在收到櫻花木板時擊殺一隻凋零，而自動化系統照樣能正常運作。

多個 <ItemLink id="pattern_provider" /> 具有相同樣板的受支援，並且並行工作。 此外，你可以讓一個樣板指定，
例如，8個鵝卵石 = 8個石頭，而不是1個鵝卵石 = 1個石頭，樣板供應器會將8個鵝卵石插入
你的熔鍊設定每次操作，而不是一次一個。

## “模式”的最一般形式

實際上，存在一種比處理樣板更“通用”的“樣板”形式。 一個 <ItemLink id="level_emitter" /> 帶有合成卡片的可以被設定為
發出紅石訊號以合成物品。 這個"樣板"不定義，甚至不關心原料。
它僅表示“如果你從此等級發射器發出紅石訊號，ME系統將在未來的某個時刻接收此物品，
不久的將來或遙遠的將來"。 這通常用於啟用和停用不需要輸入原料的無盡農場，
或者啟用一個處理迴圈合成的系統（標準自動合成無法理解），例如，“1 個鵝卵石 = 2 個鵝卵石”
如果你有一臺複製鵝卵石的機器。

# 合成器CPU

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/crafting_cpus.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

合成CPU管理合成請求/任務。 它們在執行多步驟的合成任務時儲存中間產物，
正在執行，並且影響任務的大小，以及在某種程度上影響完成的快慢。 它們是多方塊結構，並且
必須是長方體，且至少包含1個合成儲存器。

合成CPU由以下元件構成：

*   (Required) [合成儲存器](../items-blocks-machines/crafting_cpu_multiblock.md)，提供所有標準的元件大小（1k, 4k, 16k, 64k, 256k）。 它們儲存原料並
    合成中涉及的中間產物，因此CPU需要更大或更多的儲存空間來處理合成任務
    含有更多原料的
*   (Optional) <ItemLink id="crafting_accelerator" />它們會讓系統更頻繁地從樣板供應器傳送成批的原料。
    這允許，比如說，一個被6個分子裝配室包圍的樣板供應器將成分傳送給（並因此使用）所有6個裝配室，而不僅僅是一個。
*   (Optional) <ItemLink id="crafting_monitor" />，它們會顯示CPU當前正在處理的任務。 它們可以透過一個 <ItemLink id="color_applicator" />
*   (Optional) <ItemLink id="crafting_unit" />，它們只是填充空間以使CPU成為長方體。

每個合成CPU處理1個請求或任務，所以如果你想同時請求一個運算處理器和256個平滑石頭，你需要2個CPU多方塊結構。

它們可以被設定為處理來自玩家、自動化（輸出匯流排和介面）的請求，或兩者兼有。

# 樣板供應器

<Row>
<BlockImage id="pattern_provider" scale="4" />

<BlockImage id="pattern_provider" p:push_direction="up" scale="4" />

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/blocks/cable_pattern_provider.snbt" />
</GameScene>
</Row>

<ItemLink id="pattern_provider" /> 是你的自動化合成系統與世界互動的主要方式。 它們將原料推入
它們的 [樣板](../items-blocks-machines/patterns.md) 到相鄰容器中，並且物品可以插入其中以便將其插入網路。 通常
可以透過管道將機器的輸出接回附近的樣板供應器（通常是推送原料的那個）來節省一個通道
而不是使用 <ItemLink id="import_bus" /> 將機器的輸出拉入網路。

值得注意的是，由於它們直接從 [合成儲存器](../items-blocks-machines/crafting_cpu_multiblock.md#crafting-storage) 在合成器CPU中，它們
實際上永遠不會在其容器中包含材料，因此你無法從它們匯出物品。 你必須讓供應器推送
到另一個容器（如木桶）然後從中透過管道輸出。

另外需要注意的是，供應器必須一次性推出所有的合成材料，它不能推出半批次的材料。 這很有用
來利用。

樣板供應器與介面在 [子網](../ae2-mechanics/subnetworks.md)：如果介面未被修改（請求槽中沒有物品）
供應器將完全跳過介面並直接推送到該子網的 [儲存](../ae2-mechanics/import-export-storage.md),
跳過介面且不使用配方批次填充它，更重要的是，在儲存中有空間之前不插入下一批次。

支援多個具有相同樣板的樣板供應器，它們會並行工作。

樣板供應器會嘗試將其批次輪詢分配到其所有面，從而並行使用所有連線的機器。

## 變體

樣板供應器有 3 種不同的變體：普通、定向和平板。 這會影響它們推送到
合成材料推送到……、接收物品……以及提供網路連線。

*   普通的模式供應器會將原料推送到所有面，從所有面接收輸入，並且像大多數 AE2 機器一樣，充當
    就像一根向所有面提供網路連線的線纜。

*   定向樣板供應器是透過使用 <ItemLink id="certus_quartz_wrench" /> 在普通樣板供應器上更改其
    方向。 它們僅將原料推送到選定的面，從所有面接收輸入，並且特別是不提供網路
    在所選面的連線。 這允許它們在不連線網路的情況下推送到應用能源2機器，如果你想要建立子網。

*   扁平樣板供應器是一個 [線纜子部件](../ae2-mechanics/cable-subparts.md)，因此多個可以放置在同一根線纜上，從而實現緊湊的佈局。
    它們的作用類似於定向樣板供應器上的選定面，供應樣板，接收輸入，並且不
    在其表面提供網路連線。

樣板供應器可以在合成終端中在普通和平板形態之間切換。

## 設定

樣板供應器具有多種模式：

*   **阻擋模式** 如果已經有
    機器中的原料。
*   **鎖定合成** 可以在各種紅石條件下鎖定供應器，或者直到
    上一次合成的物品被插入到該特定的樣板供應器中。
*   供應器可以顯示或隱藏在 <ItemLink id="pattern_access_terminal" />.

## 優先順序

點選 GUI 右上角的扳手即可設定優先順序。 如果有多個 [樣板](../items-blocks-machines/patterns.md)
對於同一種物品，優先順序較高的供應器中的樣板將優先於優先順序較低的供應器中的樣板被使用，
除非網路沒有更高優先順序樣板的原料。

# 分子裝配室

<BlockImage id="molecular_assembler" scale="4" />

該 <ItemLink id="molecular_assembler" /> 接收輸入的物品並執行由相鄰 <ItemLink id="pattern_provider" />,
或放入的 <ItemLink id="crafting_pattern" />, <ItemLink id="smithing_table_pattern" />，或 <ItemLink id="stonecutting_pattern" />,
然後將結果推送到相鄰的容器。

它們的主要用途是放置在 <ItemLink id="pattern_provider" />. 樣板供應器在此情況下有特殊行為，
並將有關樣板的資訊連同材料一起傳送到相鄰的裝配機。 由於裝配機會自動彈出
如果裝配至相鄰的容器中（從而進入樣板供應器的返回欄位），位於樣板供應器上的裝配機
就是自動化合成樣板所需的全部條件。

<GameScene zoom="4" background="transparent">
<ImportStructure src="../assets/assemblies/assembler_tower.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>
