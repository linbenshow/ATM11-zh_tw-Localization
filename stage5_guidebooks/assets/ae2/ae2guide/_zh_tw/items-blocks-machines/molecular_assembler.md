---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "分子裝配室"
  icon: molecular_assembler
  position: 310
categories:
- machines
item_ids:
- ae2:molecular_assembler
---

# 分子裝配室

<BlockImage id="molecular_assembler" scale="8" />

分子裝配室接受輸入其中的物品，並執行由相鄰的 <ItemLink id="pattern_provider" />,
或放入的 <ItemLink id="crafting_pattern" />, <ItemLink id="smithing_table_pattern" />，或 <ItemLink id="stonecutting_pattern" />,
然後將結果推送到相鄰的容器。

這臺裝配機有一個合成樣板，指定了1個橡木原木=4個橡木板的配方。 當橡木原木被喂入上方的漏斗時，
裝配機進行合成並將橡木板噴入下方的漏斗。

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/standalone_assembler.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 分子裝配室的主要用途

然而，它們的主要用途是放在 <ItemLink id="pattern_provider" />. 樣板供應器在此情況下有特殊行為，
並將有關樣板的資訊連同材料一起傳送到相鄰的裝配機。 由於裝配機會自動彈出
如果裝配至相鄰的容器中（從而進入樣板供應器的返回欄位），位於樣板供應器上的裝配機
就是自動化合成樣板所需的全部條件。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/assembler_tower.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 升級卡

分子裝配室支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="speed_card" />

## 配方

<RecipeFor id="molecular_assembler" />

## 注意

Optifine 破壞了“推送到相鄰容器”的功能，因此大多數使用裝配機的合成設定將無法工作。