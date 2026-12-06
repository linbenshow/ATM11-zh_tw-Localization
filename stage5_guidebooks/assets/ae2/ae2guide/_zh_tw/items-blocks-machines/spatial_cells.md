---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "空間單元"
  icon: spatial_storage_cell_128
  position: 410
categories:
- tools
item_ids:
- ae2:spatial_storage_cell_2
- ae2:spatial_storage_cell_16
- ae2:spatial_storage_cell_128
- ae2:spatial_cell_component_2
- ae2:spatial_cell_component_16
- ae2:spatial_cell_component_128
---

# 空間儲存元

  <Row>
    <ItemImage id="spatial_storage_cell_2" scale="4" />

    <ItemImage id="spatial_storage_cell_16" scale="4" />

    <ItemImage id="spatial_storage_cell_128" scale="4" />
  </Row>

空間儲存元用於 [儲存實體的空間體積](../ae2-mechanics/spatial-io.md). 
它們被用在 <ItemLink id="spatial_io_port" />.

與 [儲存元件](../items-blocks-machines/storage_cells.md)，空間儲存元無法被重塑。

再次強調， **在空間儲存元被使用後，你無法重置、重塑或更改其尺寸。** 如果你想使用不同的尺寸，請製作一個新的儲存元。


## 配方

  <Row>
    <Recipe id="network/cells/spatial_storage_cell_2_cubed_storage" />

    <Recipe id="network/cells/spatial_storage_cell_16_cubed_storage" />

    <Recipe id="network/cells/spatial_storage_cell_128_cubed_storage" />
  </Row>

# 元件外殼

儲存元可以用空間元件和元件外殼製作，或者圍繞空間元件使用外殼配方合成：

<Row>
  <Recipe id="network/cells/spatial_storage_cell_2_cubed" />

  <Recipe id="network/cells/spatial_storage_cell_2_cubed_storage" />
</Row>

元件外殼本身的合成方式如下：

  <RecipeFor id="item_cell_housing" />

# 空間元件

空間元件是空間儲存元的核心。 每一級都會增加可
儲存的空間體積按8倍增加。

  <Row>
    <RecipeFor id="spatial_cell_component_2" />

    <RecipeFor id="spatial_cell_component_16" />

    <RecipeFor id="spatial_cell_component_128" />
  </Row>