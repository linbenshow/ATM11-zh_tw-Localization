---
navigation:
  title: "海綿升級"
  icon: deepnullreforged:sponge_upgrade
  parent: upgrades.md
  position: 21
item_ids:
  - deepnullreforged:sponge_upgrade
---

# 海綿升級

<Column alignItems="center" fullWidth={true}>
  <ItemImage id="deepnullreforged:sponge_upgrade" />
</Column>

當你在流體附近右鍵點選時，允許受潮版/dank/null在一次操作中吸收附近可見的源方塊。

## 可用性

- 僅限 DampNull
- 每一階

## 等級差異

| 等級 | 水平尺寸 | 垂直尺寸 |
| --- | ---: | --- |
| 紅石 | 6 | 4 |
| 青金石 | 8 | 6 |
| 鐵 | 8 | 6 |
| 金 | 10 | 8 |
| 鑽石 | 12 | 10 |
| 綠寶石 | 16 | 12 |
| 創造 | 16 | 12 |

## 備註

- 以點選的方塊為中心，掃描一個矩形區域。
- 該區域會延伸至點選位置的上方和下方。
- 僅吸收未被地形遮擋的可見源方塊。
- 使用/dank/null配置的儲罐規則，因此只會儲存符合匹配儲罐或空儲罐條件的流體。
- 如果 `voidFullFluidsOnSponge` 啟用後，即使目標匹配儲罐已滿，對準它的匹配流體仍會被吸收並虛蕪。
- 單次使用即可吸收範圍內所有可見的源方塊。

## 合成

<RecipeFor id="deepnullreforged:sponge_upgrade" fallbackText="See JEI for the current recipe." />
