---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "等級發信器"
  icon: level_emitter
  position: 220
categories:
- devices
item_ids:
- ae2:level_emitter
- ae2:energy_level_emitter
---

# 儲存狀態發信器

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/level_emitter.snbt" />
</GameScene>

儲存狀態發信器會根據
[網路儲存](../ae2-mechanics/import-export-storage.md).

還有一種版本會根據 [能量](../ae2-mechanics/energy.md) 儲存
在你的網路中。

即使你實際上沒有該物品，也可以從JEI/REI中將物品和流體拖入欄位。

手持流體容器（如桶或儲罐）右鍵，可將該流體設定為過濾器，而不是桶或儲罐物品。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

與其他 [裝置](../ae2-mechanics/devices.md)，儲存狀態發信器 *不* 需要 [頻道](../ae2-mechanics/channels.md).

## 設定

*   儲存狀態發信器可以設定為"大於等於"或"小於"模式
*   當一個 <ItemLink id="crafting_card" /> 被插入時，可以將其設定為"當物品合成時發出紅石訊號"或
    "當物品合成時發出紅石"

## 升級卡

儲存狀態發信器支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> 允許發信器根據耐久度級別進行過濾和/或忽略物品NBT
*   <ItemLink id="crafting_card" /> 啟用合成功能

## 合成功能

如果一個 <ItemLink id="crafting_card" /> 被插入時，發信器將切換到合成模式。

這啟用了兩個選項：

第一個選項“物品正在合成時發射紅石訊號”會使發射器在你的 [自動合成](../ae2-mechanics/autocrafting.md)
正在透過 <ItemLink id="pattern_provider" />. 這對於僅在特定
耗能巨大的自動化裝置實際使用時開啟非常有用。

第二個選項，"當物品合成時發出紅石"，對於特定用例非常有用，例如無盡農場和
只有機率產生輸出，而非保證產出的自動化裝置。
此設定會建立一個虛擬 [樣板](patterns.md) 供 [自動合成](../ae2-mechanics/autocrafting.md) 以供自動合成使用，針對任意物品
位於發信器的過濾槽中。
（為了正常工作，該物品必須存在一個真正的模式，且該模式 **不應存在** 在你的 <ItemLink id="pattern_provider" />)

這個"樣板"不定義，甚至不關心原料。
它僅表示“如果你從此等級發射器發出紅石訊號，ME系統將在未來的某個時刻接收此物品，
不久的將來或遙遠的將來"。 這通常用於啟用和停用不需要輸入原料的無盡農場，
或者啟用 [一個處理迴圈合成配方的系統](../example-setups/recursive-crafting-setup.md) （標準自動合成無法識別）
例如“1個鵝卵石 = 2個鵝卵石”，如果你有一臺複製鵝卵石的機器。

## 配方

<RecipeFor id="level_emitter" />

<RecipeFor id="energy_level_emitter" />
