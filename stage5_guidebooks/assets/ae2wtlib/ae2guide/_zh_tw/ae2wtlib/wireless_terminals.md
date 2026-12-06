---
navigation:
  parent: ae2wtlib/ae2wtlib-index.md
  title: "AE2WTLib無線終端"
  icon: ae2wtlib:wireless_universal_terminal
  position: 10
categories:
- ae2wtlib
item_ids:
  - ae2wtlib:wireless_pattern_encoding_terminal
  - ae2wtlib:wireless_pattern_access_terminal
---

# 無線終端

<ItemGrid>
  <ItemIcon id="ae2wtlib:wireless_universal_terminal" />
  <ItemIcon id="ae2:wireless_crafting_terminal" />
  <ItemIcon id="ae2wtlib:wireless_pattern_encoding_terminal" />
  <ItemIcon id="ae2wtlib:wireless_pattern_access_terminal" />
</ItemGrid>

除了 <ItemLink id="ae2:energy_card" />，所有 AE2WTLib 無線終端都可以使用 <ItemLink id="ae2wtlib:quantum_bridge_card" />
並組合成一個 <ItemLink id="ae2wtlib:wireless_universal_terminal" />.

就像 AE2 的 <ItemLink id="ae2:wireless_terminal" />，它可以透過快捷鍵開啟，並放置在飾品欄欄位中
（如果安裝了實現 Curio API 的模組。）

無線終端也可以像普通的 <ItemLink id="ae2:wireless_terminal" />中使用，使用一個 <ItemLink id="ae2:wireless_access_point" />

## 無線通用終端

<ItemImage id="ae2wtlib:wireless_universal_terminal" scale="3" />

該 <ItemLink id="ae2wtlib:wireless_universal_terminal" /> 是將多個無線終端組合到一個物品中。

## 無線合成終端

<ItemImage id="ae2:wireless_crafting_terminal" scale="3" />

該 <ItemLink id="ae2:wireless_crafting_terminal" /> 是合成終端的無線版本。
它有一些 [附加功能](wireless_crafting_terminal.md) 相比原版 AE2。

## 無線樣板編碼終端

<ItemImage id="ae2wtlib:wireless_pattern_encoding_terminal" scale="3" />

的無線版本 <ItemLink id="ae2:pattern_encoding_terminal" />

<RecipeFor id="ae2wtlib:wireless_pattern_encoding_terminal" />

## 無線樣板管理終端

<ItemImage id="ae2wtlib:wireless_pattern_access_terminal" scale="3" />

的無線版本 <ItemLink id="ae2:pattern_access_terminal" />

<RecipeFor id="ae2wtlib:wireless_pattern_access_terminal" />

## 附屬終端

來自其他附屬的大多數無線終端也適用於 <ItemLink id="ae2wtlib:wireless_universal_terminal" />.

## 在通用終端中不工作的終端

該 <ItemLink id="ae2:wireless_terminal" /> 不能在 <ItemLink id="ae2wtlib:wireless_universal_terminal" />,
因為它相比 <ItemLink id="ae2:wireless_crafting_terminal" />.
它也不能使用 <ItemLink id="ae2wtlib:quantum_bridge_card" />
