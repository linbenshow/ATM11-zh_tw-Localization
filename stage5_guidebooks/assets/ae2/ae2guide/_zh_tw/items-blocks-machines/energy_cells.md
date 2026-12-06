---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "能量單元"
  icon: energy_cell
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:energy_cell
- ae2:dense_energy_cell
- ae2:creative_energy_cell
---

# 能量單元

<Row gap="20">
  <BlockImage id="energy_cell" scale="8" p:fullness="4" />

  <BlockImage id="dense_energy_cell" scale="8" p:fullness="4" />

  <BlockImage id="creative_energy_cell" scale="8" />
</Row>

能量單元為網路提供更多 [能量](../ae2-mechanics/energy.md) 儲存空間。 一定量的能量快取有助於平滑
在存入或提取大量物品時的能量消耗波動，而更多的能量儲存
允許網路在無法產生能量時執行（例如夜晚使用光伏板時）或處理巨大的瞬時
能量消耗 [空間儲存](../ae2-mechanics/spatial-io.md).

## 填充條

<Row>
<BlockImage id="energy_cell" scale="4" p:fullness="0" />
<BlockImage id="energy_cell" scale="4" p:fullness="1" />
<BlockImage id="energy_cell" scale="4" p:fullness="2" />
<BlockImage id="energy_cell" scale="4" p:fullness="3" />
<BlockImage id="energy_cell" scale="4" p:fullness="4" />
</Row>

元件側面的條形指示器對應其儲存的能量多少。

*   電量低於 25% 時為 0
*   電量在 25% 至 50% 之間時為 1
*   電量在 50% 至 75% 之間時為 2
*   電量在 75% 至 99% 之間時為 3
*   電量高於 99% 時為 4

## 元件型別

*   該 <ItemLink id="energy_cell" /> 可儲存 200k AE，通常情況下只需一個就足以應對大多數使用場景，處理電力激增
    的正常網路使用需求。
*   該 <ItemLink id="dense_energy_cell" /> 可儲存 1.6M AE，適用於希望使用儲存的能量執行網路，或
    處理大型 [空間儲存](../ae2-mechanics/spatial-io.md) 裝置。
*   該 <ItemLink id="creative_energy_cell" /> 是一個用於測試的創造模式物品，可以提供無限的拋瓦！！！或其它東西。

## 配方

<Row>
  <RecipeFor id="energy_cell" />

  <RecipeFor id="dense_energy_cell" />
</Row>
