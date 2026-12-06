---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "處理器"
  icon: logic_processor
  position: 010
categories:
- misc ingredients blocks
item_ids:
- ae2:logic_processor
- ae2:calculation_processor
- ae2:engineering_processor
- ae2:printed_silicon
- ae2:printed_logic_processor
- ae2:printed_calculation_processor
- ae2:printed_engineering_processor
- ae2:silicon
---

# 處理器

<Row>
  <ItemImage id="logic_processor" scale="4" />

  <ItemImage id="calculation_processor" scale="4" />

  <ItemImage id="engineering_processor" scale="4" />
</Row>

處理器是應用能源2中的主要原料之一 [裝置](../ae2-mechanics/devices.md) 和機器。 它們也是你最早接觸的
大型自動化挑戰。 處理器共有三種，分別由金、 <ItemLink id="certus_quartz_crystal" />,
和鑽石製成。 它們是使用 [模版](presses.md) 在 <ItemLink id="inscriber" />，透過多步驟
工序（通常透過一系列壓印器和過濾管道實現）。

## 製作步驟

<Column gap="5">
  1.  收集/製作所需材料：矽、紅石、金、 <ItemLink id="certus_quartz_crystal" />，鑽石。

  <RecipeFor id="silicon" />

  <br />

  2.  壓制所需的印刷電路元件

  <Row>
    <RecipeFor id="printed_silicon" />

    <RecipeFor id="printed_logic_processor" />
  </Row>

  <Row>
    <RecipeFor id="printed_calculation_processor" />

    <RecipeFor id="printed_engineering_processor" />
  </Row>

  <br />

  3.  最終組裝

  <Row>
    <RecipeFor id="logic_processor" />

    <RecipeFor id="calculation_processor" />
  </Row>

  <RecipeFor id="engineering_processor" />
</Column>
