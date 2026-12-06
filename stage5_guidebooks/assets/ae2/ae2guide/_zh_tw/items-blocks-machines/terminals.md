---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "終端"
  icon: crafting_terminal
  position: 210
categories:
- devices
item_ids:
- ae2:terminal
- ae2:crafting_terminal
- ae2:pattern_encoding_terminal
- ae2:pattern_access_terminal
---

# 終端

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/terminals.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

雖然 <ItemLink id="pattern_provider" />, <ItemLink id="import_bus" />, <ItemLink id="storage_bus" />，等等
是 AE2 網路與世界互動的主要方式，終端是 AE2
網路與你互動。 *你*. 有幾種功能不同的變體。

終端將繼承 [管道](cables.md) 它們所安裝的。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

## 終端放置

由於終端通常是人們放置的第一個 [子元件](../ae2-mechanics/cable-subparts.md) 某人可能會放置，
通常會弄錯並將終端放反。 以下是一個正確做法和錯誤做法的示例：

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/terminal_placement.snbt" />
  <IsometricCamera yaw="195" pitch="30" />

  <LineAnnotation color="#ff3333" from="2.5 .5 .5" to="4.5 2.5 .5" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#ff3333" from="2.5 2.5 .5" to="4.5 .5 .5" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#33ff33" from="-.5 2.5 .5" to="1 .5 .5" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1 .5 .5" to="1.5 1 .5" alwaysOnTop={true} thickness="0.05"/>
</GameScene>

你仍然有一個終端和一個能源接收器，只是現在終端的方向是正確的，並且實際上
連線到網路，並且佔用空間也更小。

<a name="terminal-ui"></a>

# 終端搜尋

終端的搜尋框支援正規表示式 (*正規表示式*) 條件。 例如，你可以輸入"gtceu:.*ore"來獲取格雷科技的所有礦石。
正規表示式語法的學習留給讀者自行練習。

# 終端

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/blocks/terminal.snbt" />
  <IsometricCamera yaw="180" />
</GameScene>

你的基礎終端，允許你檢視和訪問 [網路儲存](../ae2-mechanics/import-export-storage.md)
並從你的 [自動合成](../ae2-mechanics/autocrafting.md) setup.

## 該介面

基礎終端的介面分為幾個部分

中間部分允許你訪問網路的儲存。 你可以放入物品並取出物品。 有若干
滑鼠/按鍵快捷鍵：

*   左鍵點選抓取一組。 右鍵點選抓取半組。
*   如果一個物品或流體等 能夠被 [自動合成](../ae2-mechanics/autocrafting.md),
    無論你繫結了哪個鍵用於“選取方塊”（通常是中鍵），都會彈出一個UI來指定要合成的數量。 你也可以輸入像這樣的公式 `3*64/2`,
    或輸入數量 `=32` 僅合成使你的儲存達到 32 個物品所需的數量。
*   按住 Shift 鍵會將顯示的物品凍結在原位，當物品數量發生變化或有新物品進入系統時，它們將不會重新排列。
*   用桶或其他流體容器右鍵點選將存入流體。
*   空手左鍵點選流體會提取一桶該流體（如果網路儲存中有空桶）。 用流體容器左鍵點選流體會將流體提取到容器中。

左側部分有設定按鈕用於：

*   按名稱、模組和數量等不同屬性進行排序
*   將檢視篩選為已儲存、可合成，或兩者兼有
*   將檢視篩選為物品、流體，或兩者兼有
*   更改排序方式
*   開啟詳細的終端設定視窗
*   調整終端介面的高度

在右側，有用於 <ItemLink id="view_cell" />.

中心部分的右上角（錘子按鈕）會調出 [自動合成](../ae2-mechanics/autocrafting.md) 狀態
介面，允許你檢視自動合成的進度以及每個 [合成器CPU](crafting_cpu_multiblock.md) 正在做什麼。

## 配方

<RecipeFor id="terminal" />

<a name="crafting-terminal-ui"></a>

# 合成終端

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/blocks/crafting_terminal.snbt" />
  <IsometricCamera yaw="180" />
</GameScene>

合成終端類似於普通終端，擁有所有相同的設定和部分，但增加了一個會自動
從……中補充 [網路儲存](../ae2-mechanics/import-export-storage.md). Shift點選輸出物品時請小心！

你應該儘快將你的終端升級為合成終端。

## 該介面

合成終端具有與普通終端相同的UI，但在中間增加了一個合成網格。

還有2個額外按鈕，用於將合成網格中的物品清空至網路儲存或你的物品欄。

## 配方

<RecipeFor id="crafting_terminal" />

<a name="pattern-encoding-terminal-ui"></a>

# 樣板編碼終端

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/blocks/pattern_encoding_terminal.snbt" />
  <IsometricCamera yaw="180" />
</GameScene>

樣板編碼終端類似於普通終端，擁有所有相同的設定和部分，但增加了一個
[樣板](patterns.md) 編碼介面。 它看起來類似於合成終端的介面，但這個合成網格實際上並不
執行合成。

除了合成終端之外，你應該還擁有一個這樣的終端。

## 該介面

樣板編碼終端擁有與普通終端相同的介面，但增加了一個 [樣板](patterns.md) 編碼介面。

樣板編碼介面包含幾個部分：

一個用於放入 <ItemLink id="blank_pattern" />.

一個大箭頭，用於編碼樣板。

用於存放已編碼樣板的欄位。 要編輯現有的樣板，請將樣板放入此槽。 你可以點選"編碼"箭頭以新資料覆蓋。

右側的4個標籤頁可選擇樣板型別：

*   合成
*   加工
*   鍛造
*   切石

中央UI會根據要編碼的樣板型別而變化：

*   在合成模式：
    *   在 JEI/REI 中左鍵點選或拖拽原料來組成配方。 右鍵點選以移除該原料。
    *   啟用替換功能後，可以用任意種類的木板來合成手持工作臺等物品。 這應該僅用於
        在絕對必要時。
    *   流體替換允許使用儲存的流體來代替流體桶。
    *   你也可以直接從 JEI/REI 的配方介面編碼樣板。

*   在處理模式：
    * 在 JEI/REI 中左鍵或右鍵點選，或拖拽原料來指定配方的輸入和輸出。
    * 手持流體容器（如桶或儲罐）右鍵點選，可以將該流體設定為原料，而不是桶或儲罐物品。
    * 手持物品堆疊時，左鍵放置整組物品，右鍵放置一個物品。 左鍵點選現有的原料組以
        移除整組，右鍵點選將組減量 1。 使用你繫結到"選取方塊"的按鍵/按鈕（通常是滑鼠中鍵）
        允許你指定物品或流體的精確數量。
    * 輸出槽有一個主輸出和空間，用於容納任何你希望自動合成演算法知道的副產物。
    * 輸入槽和輸出槽均可滾動，因此你可以擁有81種不同的原料和26種副產物。
    * 你也可以直接從 JEI/REI 的配方介面編碼樣板。

*   鍛造和切石模式的介面分別類似於鍛造臺和切石機。

## 配方

<RecipeFor id="pattern_encoding_terminal" />

<a name="pattern-access-terminal-ui"></a>

# 樣板管理終端

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/blocks/pattern_access_terminal.snbt" />
  <IsometricCamera yaw="180" />
</GameScene>

樣板管理終端允許訪問網路上的所有樣板供應器。
這是為了解決一個特定問題：在密集的塔狀結構中 <ItemLink id="pattern_provider" />
和 <ItemLink id="molecular_assembler" />，你無法直接訪問供應器來插入新的樣板。 此外，
也許你很懶，不想穿過整個基地去插入或更新一個 [樣板](patterns.md).

## 該介面

該終端的介面與其他所有終端都不同。

它有關於終端高度以及顯示哪些樣板供應器的設定。

終端中的每一行對應一個特定的樣板供應器。

終端中的樣板供應器按其所連線的方塊進行排序和分組，
或者你給它們起的名字（使用一個 <ItemLink id="name_press" /> 或鐵砧）。

## 配方

<RecipeFor id="pattern_access_terminal" />
