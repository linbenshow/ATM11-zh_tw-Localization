---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "壓印機"
  icon: inscriber
  position: 310
categories:
- machines
item_ids:
- ae2:inscriber
---

# 壓印器

<BlockImage id="inscriber" scale="8" />

壓印器用於刻印電路和 [處理器](processors.md) 使用 [模版](presses.md)，並將各種物品粉碎成塵土。
它可以接受AE2的能量（AE）或Fabric/Forge能量（E/FE）。 它可以配置方向，以便從不同側面
將它們插入到其容器的不同欄位中。 為了方便操作，它可以用 <ItemLink id="certus_quartz_wrench" />.
它也可以被設定為將合成的結果推入相鄰的容器中。

輸入快取的大小可以調整。 例如，如果你想從一個容器輸入到一個巨大的壓印器陣列，
你想要一個小快取，以便材料能在壓印器之間更最佳化地分配（而不是第一個
壓印器填滿64個物品，其餘為空）。

4個電路模版用於合成 [處理器](processors.md)

<Row>
  <ItemImage id="silicon_press" scale="4" />

  <ItemImage id="logic_processor_press" scale="4" />

  <ItemImage id="calculation_processor_press" scale="4" />

  <ItemImage id="engineering_processor_press" scale="4" />
</Row>

雖然名稱壓印器可以像鐵砧一樣命名方塊，便於在 <ItemLink id="pattern_access_terminal" />.

<ItemImage id="name_press" scale="4" />

## 設定

* 壓印器可以設定為分面模式（如下所述），或者允許從任何面輸入到任何欄位，由內部過濾器決定
    物品放在哪裡。 在非方向模式下，物品無法從頂部和底部欄位中提取。
* 壓印器可以被設定為將物品推入相鄰的容器中。
* 輸入快取的大小可以調整，大選項適用於手動輸入的獨立壓印器，
小型選項是為了讓大型並行設施更加可行。

## GUI介面與方向配置

在分面模式下，壓印器會根據你插入或提取物品的側面來過濾物品的去向。

![壓印器介面](../assets/diagrams/inscriber_gui.png) ![壓印器方向](../assets/diagrams/inscriber_sides.png)

A. **頂部輸入** 從壓印器的頂部訪問（物品既可以被推入此槽，也可以被拉出）

B. **中部輸入** 從壓印器的左側、右側、前方和後方插入（物品只能被推入此槽，無法被拉出）

C. **底部輸入** 從壓印器的底部訪問（物品既可以被推入此槽，也可以被拉出）

D. **輸出** 從壓印器的左側、右側、前方和後方拉出（物品只能從此槽拉出，無法被推入）

## 輕鬆自動化

例如，其朝向和旋轉特性意味著你可以像這樣對壓印器進行半自動化：

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/inscriber_hopper_automation.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

或者只是在非分面模式下透過管道輸入和輸出壓印器。

## 升級卡

壓印器支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="speed_card" />

## 配方

<RecipeFor id="inscriber" />
