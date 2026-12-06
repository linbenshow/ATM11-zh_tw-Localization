---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "物質聚合器"
  icon: condenser
  position: 310
categories:
- machines
item_ids:
- ae2:condenser
---

# 物質聚合器

<BlockImage id="condenser" scale="8" />

物質聚合器可以用作垃圾桶，或者用於製造 <ItemLink id="matter_ball" /> 和
[奇點](singularities.md). 它可以接受任何物品、流體等等。 一個儲存單元可以儲存。

## 設定/配方

*   在垃圾桶模式下，物質聚合器會銷燬所有進入其中的物品
*   在物質球模式下，聚合器會製造 <ItemLink id="matter_ball" /> 無論你放入什麼。
    此模式要求你將一個儲存元件放入聚合器的上方欄位。 物質球需要 256 個物品或桶
    每個，所以一個 <ItemLink id="cell_component_1k" /> （提供 8192 bits 的容量）就綽綽有餘了。
*   在奇點模式下，聚合器會製造 [奇點](singularities.md) 無論你放入什麼。
    此模式要求你將一個儲存元件放入聚合器的上方欄位。 奇點需要 256,000 個物品或桶
    每個，所以一個 <ItemLink id="cell_component_64k" /> （提供 524,288 bits 的容量）就綽綽有餘了。

請注意，在後兩種產出資源的模式中，物質聚合器 *會* 積壓並且將
如果能量和輸出物品緩衝區都已完全填滿，則不再接受任何輸入。

## 配方

<RecipeFor id="condenser" />
