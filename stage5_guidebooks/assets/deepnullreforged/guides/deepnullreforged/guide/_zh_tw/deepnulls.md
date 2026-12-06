---
navigation:
  title: DeepNulls
  icon: deepnullreforged:deep_null_0
  position: 1
item_ids:
  - deepnullreforged:deep_null_0
  - deepnullreforged:deep_null_1
  - deepnullreforged:deep_null_2
  - deepnullreforged:deep_null_3
  - deepnullreforged:deep_null_4
  - deepnullreforged:deep_null_5
  - deepnullreforged:deep_null_6
---

# DeepNulls

<Column alignItems="center" fullWidth={true}>
  <ItemGrid>
    <ItemIcon id="deepnullreforged:deep_null_0" />
    <ItemIcon id="deepnullreforged:deep_null_1" />
    <ItemIcon id="deepnullreforged:deep_null_2" />
    <ItemIcon id="deepnullreforged:deep_null_3" />
    <ItemIcon id="deepnullreforged:deep_null_4" />
    <ItemIcon id="deepnullreforged:deep_null_5" />
    <ItemIcon id="deepnullreforged:deep_null_6" />
  </ItemGrid>
</Column>

![DeepNull 圖形介面](images/deepnull-and-tiers.png)

DeepNull 是 DeepNull Reforged 中用於儲存物品的部分。 每個欄位鎖定一種物品型別，且可容納的數量遠超正常的一組，而選中的欄位可以直接使用手中的物品進行放置或使用。

## 核心功能

- 大容量單槽物品儲存
- 每欄位提取和放置規則
- 直接使用儲存的方塊、桶、食物、藥水以及許多其他右鍵物品
- 自動拾取匹配的儲存物品
- 轉接塢自動化支援
- JEI 合成轉移支援

## 等級細分

| 等級 | 欄位 | 單槽容量 |
| --- | ---: | ---: |
| 紅石 | 9 | 128 |
| 青金石 | 18 | 512 |
| 鐵 | 27 | 1,152 |
| 金 | 36 | 2,048 |
| 鑽石 | 45 | 3,200 |
| 綠寶石 | 54 | 2,147,483,647 |
| 創造 | 54 | 2,147,483,647 |

## 按等級升級訪問

| 等級 | 支援的升級 |
| --- | --- |
| 紅石 | 桶、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |
| 青金石 | 桶、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |
| 鐵 | 過濾器、桶、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |
| 金 | 過濾器、桶、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |
| 鑽石 | 過濾器、桶、能量、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |
| 綠寶石 | 過濾器、桶、能量、深層能量、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |
| 創造 | 過濾器、桶、能量、自動餵食、自動燒煉、基礎壓縮、高階壓縮、造石加工機、終界 |

參見 [升級卡](upgrades.md) 以檢視完整的細分。

## 合成

DeepNull 可以直接由等級面板合成，或者透過十字形排列下一級面板包裹上一級 DeepNull 進行升級。

### 基礎配方

<RecipeFor id="deepnullreforged:deep_null_0" fallbackText="See JEI for the current DeepNull recipe." />

### 面板配方

<RecipeFor id="deepnullreforged:deep_null_panel_0" fallbackText="See JEI for the current panel recipe." />

## 相關頁面

- [DampNulls](dampnulls.md)
- [升級卡](upgrades.md)
- [控制、JEI 和自動化](controls-jei-and-automation.md)

