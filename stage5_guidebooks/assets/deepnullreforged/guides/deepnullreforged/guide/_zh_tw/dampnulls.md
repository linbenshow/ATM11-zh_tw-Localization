---
navigation:
  title: DampNulls
  icon: deepnullreforged:damp_null_0
  position: 2
item_ids:
  - deepnullreforged:damp_null_0
  - deepnullreforged:damp_null_1
  - deepnullreforged:damp_null_2
  - deepnullreforged:damp_null_3
  - deepnullreforged:damp_null_4
  - deepnullreforged:damp_null_5
  - deepnullreforged:damp_null_6
---

# DampNulls

<Column alignItems="center" fullWidth={true}>
  <ItemGrid>
    <ItemIcon id="deepnullreforged:damp_null_0" />
    <ItemIcon id="deepnullreforged:damp_null_1" />
    <ItemIcon id="deepnullreforged:damp_null_2" />
    <ItemIcon id="deepnullreforged:damp_null_3" />
    <ItemIcon id="deepnullreforged:damp_null_4" />
    <ItemIcon id="deepnullreforged:damp_null_5" />
    <ItemIcon id="deepnullreforged:damp_null_6" />
  </ItemGrid>
</Column>

![DampNull 介面](images/dampnull.png)

DampNull 是本模組中負責流體儲存的部分。 它們按罐儲存流體，可以在世界中放置和拾取流體源，並且可以透過機器人轉接塢或 Shift 右鍵點選傳輸與儲罐和自動化互動。

## 核心功能

- 多罐流體儲存
- 流體源放置與拾取
- 機器人轉接塢流體與化學品自動化
- Shift 右鍵點選與相容儲罐傳輸
- 透過化學品升級實現可選的通用機械化學品支援

## 等級細分

| 等級 | 流體槽數 | 每罐容量 |
| --- | ---: | ---: |
| 紅石 | 9 | 8,000 mB |
| 青金石 | 9 | 16,000 mB |
| 鐵 | 9 | 32,000 mB |
| 金 | 18 | 64,000 mB |
| 鑽石 | 18 | 128,000 mB |
| 綠寶石 | 18 | 256,000 mB |
| 創造 | 18 | 無限風格的行為 |

## 按等級升級訪問

所有等級的 DampNull 均支援：

- 造石機
- 黑曜石生成機
- 海綿升級
- 化學品升級
- 終界升級

## 合成

DampNull 可以直接合成，從上一級 DampNull 升級，或者在虛空工作臺中由同等級的 DeepNull 加上桶升級轉換而來。

### 基礎配方

<RecipeFor id="deepnullreforged:damp_null_0" fallbackText="See JEI for the current DampNull recipe." />

## 相關頁面

- [DeepNulls](deepnulls.md)
- [升級卡](upgrades.md)
- [控制、JEI 和自動化](controls-jei-and-automation.md)

