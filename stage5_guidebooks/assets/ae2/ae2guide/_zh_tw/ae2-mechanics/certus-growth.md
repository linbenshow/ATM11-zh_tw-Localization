---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "賽特斯石英生長"
  icon: quartz_cluster
---

# 賽特斯石英生長

## 基本上是從入門頁面複製貼上過來的

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/budding_certus_1.snbt" />
</GameScene>

水晶石英芽將從 [賽特斯石英母巖](../items-blocks-machines/budding_certus.md)，類似於紫水晶。 如果你破壞了一個未完成
生長，它會掉落一個 <ItemLink id="certus_quartz_dust" />，不受時運影響。 如果你破壞一個完全長好的簇，它將掉落四個
<ItemLink id="certus_quartz_crystal" />，而時運會增加這個數量。

賽特斯石英母巖共有 4 個等級：完美、微瑕、破缺和損壞，你最初
在……中找到它們 [隕石](../ae2-mechanics/meteorites.md).

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_blocks.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

每次晶體生長一個階段，母巖就有機會降級一個階段，最終變成
一塊普通的賽特斯石英方塊。 可透過將母巖（或一塊
賽特斯石英塊）在水中，配以一個或多個 <ItemLink id="charged_certus_quartz_crystal" />.

<RecipeFor id="damaged_budding_quartz" />

無瑕的賽特斯石英母巖不會退化，並且會無限生成賽特斯石英。 然而，它們無法被合成或移動
需要用鎬挖掘，即使附魔了絲綢之觸也是如此。 （它們 *會* 透過空間儲存進行移動 [空間儲存](../ae2-mechanics/spatial-io.md) though)

水晶石英芽單獨生長時非常緩慢。 幸運的是 <ItemLink id="growth_accelerator" /> 極大地
當放置在母巖旁邊時，會加速這一過程。 你應該優先製作幾個。

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_certus_2.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

複雜的互動機制意味著，母巖被覆蓋的每一面都會降低母巖的累積生長速率，
這最終會抵消更多加速器帶來的效果。 經驗測試結果如下：

![物品/分鐘用於計算比率](../assets/diagrams/certus_farm_speed_chart_1.png)

![常見的裝置](../assets/diagrams/certus_farm_speed_chart_2.png)

如果你沒有足夠的石英來製作一個 <ItemLink id="energy_acceptor" /> 或 <ItemLink id="vibration_chamber" />,
你可以製作一個 <ItemLink id="crank" /> 並把它裝在你的加速器末端。

自動收穫賽特斯石英是 [此處描述](../example-setups/simple-certus-farm.md).