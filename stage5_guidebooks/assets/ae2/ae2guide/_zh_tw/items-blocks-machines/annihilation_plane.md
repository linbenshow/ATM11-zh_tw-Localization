---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME破壞面板"
  icon: annihilation_plane
  position: 210
categories:
- devices
item_ids:
- ae2:annihilation_plane
---

# 破壞面板

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/annihilation_plane.snbt" />
</GameScene>

ME破壞面板破壞方塊並拾取物品。 它的工作方式類似於一個 <ItemLink id="import_bus" />，將物品推入
進入 [網路儲存](../ae2-mechanics/import-export-storage.md). 為了讓物品被拾取，它們必須與
面板的面，它不會在一個區域內拾取。

破壞面板可以附魔任何鎬的附魔，所以是的，你可以在幾個面板上附魔瘋狂的時運等級並且
[自動化礦物處理](../example-setups/ore-fortuner.md) 如果你的模組包允許這樣做。 此外，絲綢之觸的作用是
你期望的那樣，效率降低破壞方塊的能量消耗，耐久有機率不消耗任何能量。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

**記得在你的區塊認領中啟用假玩家**

## 過濾

ME破壞面板只有在能將產生的掉落物/物品儲存
在其網路中。 這意味著要過濾一個， *你必須限制其網路上可以儲存的內容*，最可能的方法是放置
它在一個 [子網路](../ae2-mechanics/subnetworks.md). 一個 <ItemLink id="storage_bus" /> 或 [電芯](../items-blocks-machines/storage_cells.md)
可以 [分割槽](cell_workbench.md) 來實現這一點。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/annihilation_filtering.snbt" />

  <DiamondAnnotation pos="1 0.5 0.5" color="#00ff00">
        過濾至你想要破壞的物體掉落的任何東西。
  </DiamondAnnotation>

  <DiamondAnnotation pos=".5 0.5 2.5" color="#00ff00">
        分割槽至你想要破壞的物體掉落的任何東西。
  </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

同樣，它過濾 *透過物品掉落* 因此，例如，如果你想過濾破壞 <ItemLink id="minecraft:amethyst_cluster" />,
你需要一把附魔了絲綢之觸的剪刀（plane），否則之前的每個生長階段都不會掉落任何東西，剪刀依然會將其破壞
因為網路總是可以儲存“無”

## 配方

<RecipeFor id="annihilation_plane" />
