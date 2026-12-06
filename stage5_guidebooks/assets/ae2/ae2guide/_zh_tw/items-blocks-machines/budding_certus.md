---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "賽特斯石英母巖"
  icon: flawless_budding_quartz
  position: 010
categories:
- misc ingredients blocks
item_ids:
- ae2:flawless_budding_quartz
- ae2:flawed_budding_quartz
- ae2:chipped_budding_quartz
- ae2:damaged_budding_quartz
- ae2:small_quartz_bud
- ae2:medium_quartz_bud
- ae2:large_quartz_bud
- ae2:quartz_cluster
---

# 賽特斯石英母巖

（另見 [賽特斯石英生長](../ae2-mechanics/certus-growth.md))

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_blocks.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

賽特斯石英芽將從賽特斯石英母巖上長出，類似於紫水晶。 這些發現於 [隕石](../ae2-mechanics/meteorites.md).
賽特斯石英母巖共有4個等級：無瑕、有瑕、開裂和損壞。 它們最容易被識別
藉助 HWYLA、翡翠等模組 (或 F3 螢幕)

對於有瑕、開裂和損壞的賽特斯石英母巖，每當晶芽生長到下一階段時，母巖都有機率
降低一個等級，最終變成普通的 <ItemLink id="quartz_block" />.

無瑕的賽特斯石英母巖不會因為生長晶芽而降級，並充當無限資源。

如果用普通鎬挖掘，賽特斯石英母巖將降低 1 個等級。 如果用鎬挖掘
附魔絲綢之觸後，它們不會損耗，除非它們擁有完美之力。 **這意味著無瑕的賽特斯石英母巖無法
被鎬拾取並移動**. 取而代之的是， [空間儲存](../ae2-mechanics/spatial-io.md) 可用於
剪下並貼上周圍的無瑕母巖。

## 配方

有瑕、開裂和損壞的賽特斯石英母巖可以透過投擲上一階的母巖（或 <ItemLink id="quartz_block" />)
在水中且帶有一個或多個 <ItemLink id="charged_certus_quartz_crystal" />.

無瑕的賽特斯石英母巖無法合成，只能在世界中找到。

<Row>
  <RecipeFor id="damaged_budding_quartz" />

  <RecipeFor id="chipped_budding_quartz" />

  <RecipeFor id="flawed_budding_quartz" />
</Row>
