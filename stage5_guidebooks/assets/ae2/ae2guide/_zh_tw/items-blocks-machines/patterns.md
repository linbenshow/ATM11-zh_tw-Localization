---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "模具"
  icon: crafting_pattern
  position: 410
categories:
- tools
item_ids:
- ae2:blank_pattern
- ae2:crafting_pattern
- ae2:processing_pattern
- ae2:smithing_table_pattern
- ae2:stonecutting_pattern
---

# 模具

<ItemImage id="crafting_pattern" scale="4" />

樣板是在 <ItemLink id="pattern_encoding_terminal" /> 由空白樣板製成，並插入 <ItemLink id="pattern_provider" />
或 <ItemLink id="molecular_assembler" />.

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

多個 <ItemLink id="pattern_provider" /> 具有相同樣板的受支援，並且並行工作。 此外，你還可以設定這樣的樣板：
例如，8個鵝卵石 ⇒ 8個石頭，而不是1個鵝卵石 ⇒ 1個石頭，樣板供應器會將8個鵝卵石插入
你的冶煉裝置每次處理的數量，而不是一次只處理一個。

## 配方

<RecipeFor id="blank_pattern" />
