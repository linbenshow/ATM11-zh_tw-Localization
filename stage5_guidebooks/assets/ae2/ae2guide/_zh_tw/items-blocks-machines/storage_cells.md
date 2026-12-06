---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "儲存元件"
  icon: item_storage_cell_1k
  position: 410
categories:
- tools
item_ids:
- ae2:item_cell_housing
- ae2:fluid_cell_housing
- ae2:cell_component_1k
- ae2:cell_component_4k
- ae2:cell_component_16k
- ae2:cell_component_64k
- ae2:cell_component_256k
- ae2:item_storage_cell_1k
- ae2:item_storage_cell_4k
- ae2:item_storage_cell_16k
- ae2:item_storage_cell_64k
- ae2:item_storage_cell_256k
- ae2:fluid_storage_cell_1k
- ae2:fluid_storage_cell_4k
- ae2:fluid_storage_cell_16k
- ae2:fluid_storage_cell_64k
- ae2:fluid_storage_cell_256k
---

# 儲存元件

<Column>
  <Row>
    <ItemImage id="item_storage_cell_1k" scale="4" />

    <ItemImage id="item_storage_cell_4k" scale="4" />

    <ItemImage id="item_storage_cell_16k" scale="4" />

    <ItemImage id="item_storage_cell_64k" scale="4" />

    <ItemImage id="item_storage_cell_256k" scale="4" />
  </Row>

  <Row>
    <ItemImage id="fluid_storage_cell_1k" scale="4" />

    <ItemImage id="fluid_storage_cell_4k" scale="4" />

    <ItemImage id="fluid_storage_cell_16k" scale="4" />

    <ItemImage id="fluid_storage_cell_64k" scale="4" />

    <ItemImage id="fluid_storage_cell_256k" scale="4" />
  </Row>
</Column>

儲存元件是應用能源中主要的儲存方式之一。 它們放置在 <ItemLink id="drive" />
或 <ItemLink id="me_chest" />.

參見 [位元組與型別](../ae2-mechanics/bytes-and-types.md) 以瞭解其位元組和型別容量的說明。

單元可被解體回儲存元件和外殼：先清空單元，然後手持單元Shift+右鍵點選。

<Row>
    <Recipe id="upgrade/item_storage_cell_1k_to_4k" />

    你可以透過在合成終端中將儲存元件與更高等級的儲存元件合併，來將其升級到更高等級。其中的內容將被保留，並會返還較低等級的元件。
</Row>

## 型別數量變化時的儲存容量

該 [型別的前置消耗](../ae2-mechanics/bytes-and-types.md) 使得僅儲存1種型別的元件，其容量是使用了全部63種型別的元件的2倍。

| 元件                                     | 使用1種型別時的元件總容量 | 使用63種型別時的元件總容量 |
| ---------------------------------------- | ----------------------------------------: | ------------------------------------------: |
| <ItemLink id="item_storage_cell_1k" />   |                                     8,128 |                                       4,160 |
| <ItemLink id="item_storage_cell_4k" />   |                                    32,512 |                                      16,640 |
| <ItemLink id="item_storage_cell_16k" />  |                                   130,048 |                                      66,560 |
| <ItemLink id="item_storage_cell_64k" />  |                                   520,192 |                                     266,240 |
| <ItemLink id="item_storage_cell_256k" /> |                                 2,080,768 |                                   1,064,960 |


## 劃分

元件可以被過濾以只接受特定的物品，類似於 <ItemLink id="storage_bus" /> 可以被過濾。 這是
在 <ItemLink id="cell_workbench" />.

即使你實際上沒有該物品，也可以將物品從JEI/REI拖入欄位中。

## 升級卡

儲存元件支援以下 [升級卡](upgrade_cards.md)，透過以下方式插入： <ItemLink id="cell_workbench" />:

*   <ItemLink id="fuzzy_card" /> （流體元件不可用）允許元件按耐久度分割槽和/或忽略物品NBT
*   <ItemLink id="inverter_card" /> 將過濾器從白名單切換到黑名單
*   <ItemLink id="equal_distribution_card" /> 為每種型別分配相同數量的元件位元組空間，因此一種型別無法填滿整個元件
*   <ItemLink id="void_card" /> 如果元件已滿（或該特定型別的分配空間
    均分卡的情況），對於防止農場堵塞很有用。 請注意對此進行分割槽！
*   便攜元件可以接受 <ItemLink id="energy_card" /> 以增加其電池容量

## 著色

行動式物品和流體元件可以像皮革套裝一樣著色，將它們與染料一起合成即可。

# 元件外殼

元件可以使用一個儲存元件和一個元件外殼合成，或者圍繞一個儲存元件使用元件外殼配方合成：

<Row>
  <Recipe id="network/cells/item_storage_cell_1k" />

  <Recipe id="network/cells/item_storage_cell_1k_storage" />
</Row>

元件外殼本身的合成方式如下：

<Row>
  <RecipeFor id="item_cell_housing" />

  <RecipeFor id="fluid_cell_housing" />
</Row>

# 儲存元件

儲存元件是所有AE2元件的核心，決定了元件的容量。 每個等級都會增加容量
4倍，且消耗3個前一階物品。

<Column>
  <Row>
    <RecipeFor id="cell_component_1k" />

    <RecipeFor id="cell_component_4k" />

    <RecipeFor id="cell_component_16k" />
  </Row>

  <Row>
    <RecipeFor id="cell_component_64k" />

    <RecipeFor id="cell_component_256k" />
  </Row>
</Column>

# 物品儲存元件

物品儲存元件最多可容納63種不同的物品，並且提供所有標準容量。

<Column>
  <Row>
    <Recipe id="network/cells/item_storage_cell_1k_storage" />

    <Recipe id="network/cells/item_storage_cell_4k_storage" />

    <Recipe id="network/cells/item_storage_cell_16k_storage" />
  </Row>

  <Row>
    <Recipe id="network/cells/item_storage_cell_64k_storage" />

    <Recipe id="network/cells/item_storage_cell_256k_storage" />
  </Row>
</Column>

## 行動式物品儲存

它們充當了一個微型的 <ItemLink id="me_chest" /> 你口袋裡的倉庫，或者像一種揹包。 它們可以在 <ItemLink id="charger" />

與標準儲存單元不同，這些實際上 *降低* 型別容量隨著位元組容量的增加而增加，並且具有一半的
總位元組容量。

除了所有元件都可以接收的升級卡外，這些還可以接受 <ItemLink id="energy_card" /> 以升級其內建電池。

<Column>
  <Row>
    <RecipeFor id="portable_item_cell_1k" />

    <RecipeFor id="portable_item_cell_4k" />

    <RecipeFor id="portable_item_cell_16k" />
  </Row>

  <Row>
    <RecipeFor id="portable_item_cell_64k" />

    <RecipeFor id="portable_item_cell_256k" />
  </Row>
</Column>

# 流體儲存元件

流體儲存元件最多可容納5種不同的流體，並且提供所有標準容量。

<Column>
  <Row>
    <Recipe id="network/cells/fluid_storage_cell_1k_storage" />

    <Recipe id="network/cells/fluid_storage_cell_4k_storage" />

    <Recipe id="network/cells/fluid_storage_cell_16k_storage" />
  </Row>

  <Row>
    <Recipe id="network/cells/fluid_storage_cell_64k_storage" />

    <Recipe id="network/cells/fluid_storage_cell_256k_storage" />
  </Row>
</Column>

## 行動式流體儲存

它們充當了一個微型的 <ItemLink id="me_chest" /> 你口袋裡的倉庫，或者像一種揹包。 它們可以在 <ItemLink id="charger" />

與標準儲存單元不同，這些實際上 *降低* 型別容量隨著位元組容量的增加而增加，並且具有一半的
總位元組容量。

除了所有元件都可以接收的升級卡外，這些還可以接受 <ItemLink id="energy_card" /> 以升級其內建電池。

<Column>
  <Row>
    <RecipeFor id="portable_fluid_cell_1k" />

    <RecipeFor id="portable_fluid_cell_4k" />

    <RecipeFor id="portable_fluid_cell_16k" />
  </Row>

  <Row>
    <RecipeFor id="portable_fluid_cell_64k" />

    <RecipeFor id="portable_fluid_cell_256k" />
  </Row>
</Column>

# 創造模式儲存元件

<Row>
  <ItemImage id="creative_storage_cell" scale="2" />
</Row>

創造模式元件 **不提供無限儲存**. 相反，它們充當所
物品或流體 [分割槽](cell_workbench.md) 將其劃分給。
