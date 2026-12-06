---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "物質炮"
  icon: matter_cannon
  position: 410
categories:
- tools
item_ids:
- ae2:matter_cannon
---

# 物質炮

<ItemImage id="matter_cannon" scale="4" />

物質炮是一種行動式超電磁炮，可以發射小型物品作為彈射物，例如 <ItemLink id="matter_ball" /> 和金屬粒。 傷害
取決於被髮射的物品，“較重”的物品如金粒（10點傷害）造成的傷害比較輕的物品如物質球（2點傷害）更高。
它每次射擊消耗 1600 AE 的基礎能量。

當配置選項“matterCannonBlockDamage”為 true 時，火炮將根據方塊的硬度和
彈藥造成的傷害。

其能量可以在 <ItemLink id="charger" />.

物質炮的行為類似於 [儲存元件](storage_cells.md)，並且其彈藥彈夾最簡單的填充方式是將
將火炮放入 <ItemLink id="me_chest" />

## 升級卡

物質炮支援以下 [升級卡](upgrade_cards.md)，透過以下方式插入： <ItemLink id="cell_workbench" />:

*   <ItemLink id="fuzzy_card" /> 允許按傷害等級對儲存單元進行分割槽和/或忽略物品 NBT
*   <ItemLink id="inverter_card" /> 將過濾器從白名單切換到黑名單
*   <ItemLink id="speed_card" /> 增加每次射擊消耗的能量，使其以更大的威力發射。
*   <ItemLink id="void_card" /> 當儲存單元已滿時，清空輸入的物品。 請注意對此進行分割槽！
*   <ItemLink id="energy_card" /> 以增加電池容量

## 配方

<RecipeFor id="matter_cannon" />
